#!/usr/bin/env python3
"""Audit requirements.txt against the code that actually imports packages.

Checks (each failure prints an actionable message):
  1. Strict pinning     - every requirement uses ``==`` (no ranges, no bare names).
  2. No duplicates      - a distribution is declared only once.
  3. Missing packages   - third-party imports in src/ and notebooks/ that no
                          requirement provides.
  4. Unused packages    - requirements nothing imports (minus the configured
                          ``ignore-unused`` tooling list).
  5. Version consistency - installed version == pinned version.

Configuration lives in ``[tool.requirements-audit]`` in pyproject.toml.
Run after ``pip install -r requirements.txt`` so imports can be mapped to
distributions via installed metadata.
"""

from __future__ import annotations

import ast
import json
import re
import sys
import tomllib
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQ_LINE = re.compile(
    r"^(?P<name>[A-Za-z0-9][A-Za-z0-9._-]*)(?P<extras>\[[^\]]*\])?\s*(?P<spec>.*)$"
)


def norm(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def load_config() -> dict:
    with open(ROOT / "pyproject.toml", "rb") as fh:
        return tomllib.load(fh).get("tool", {}).get("requirements-audit", {})


def parse_requirements(path: Path) -> tuple[dict[str, str], list[str]]:
    pins: dict[str, str] = {}
    errors: list[str] = []
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.split("#", 1)[0].strip()
        if not line or line.startswith("-"):
            continue
        m = REQ_LINE.match(line)
        if not m:
            errors.append(f"{path.name}:{lineno}: cannot parse '{raw.strip()}'")
            continue
        name, spec = norm(m["name"]), m["spec"].split(";")[0].strip()
        if not re.fullmatch(r"==\s*[0-9][A-Za-z0-9.+!_-]*", spec):
            errors.append(
                f"{path.name}:{lineno}: '{m['name']}' is not strictly pinned "
                f"(found '{spec or 'no version'}'; use '{m['name']}==<version>')"
            )
            continue
        if name in pins:
            errors.append(f"{path.name}:{lineno}: duplicate requirement '{m['name']}'")
        pins[name] = spec.lstrip("= ").strip()
    return pins, errors


def code_from_notebook(path: Path) -> str:
    nb = json.loads(path.read_text(encoding="utf-8"))
    chunks = []
    for cell in nb.get("cells", []):
        if cell.get("cell_type") != "code":
            continue
        src = "".join(cell.get("source", []))
        if src.lstrip().startswith("%%"):  # cell magic: not Python
            continue
        # drop line magics / shell escapes so ast can parse the rest
        chunks.append(
            "\n".join(
                "pass" if ln.lstrip().startswith(("%", "!")) else ln for ln in src.splitlines()
            )
        )
    return "\n\n".join(chunks)


def imported_top_levels(paths: list[Path]) -> tuple[set[str], list[str]]:
    found: set[str] = set()
    warnings: list[str] = []
    for path in paths:
        try:
            code = (
                code_from_notebook(path)
                if path.suffix == ".ipynb"
                else path.read_text(encoding="utf-8")
            )
            tree = ast.parse(code)
        except (SyntaxError, ValueError, json.JSONDecodeError) as exc:
            warnings.append(f"skipped {path.relative_to(ROOT)}: {exc}")
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                found.update(a.name.split(".")[0] for a in node.names)
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                found.add(node.module.split(".")[0])
    return found, warnings


def main() -> int:
    cfg = load_config()
    ignore_unused = {norm(n) for n in cfg.get("ignore-unused", [])}
    aliases = {k: norm(v) for k, v in cfg.get("import-aliases", {}).items()}

    problems: list[str] = []
    pins: dict[str, str] = {}
    for req in cfg.get("requirements", ["requirements.txt"]):
        p, errs = parse_requirements(ROOT / req)
        pins.update(p)
        problems += errs

    files: list[Path] = []
    local_modules: set[str] = set()
    for folder in cfg.get("scan", ["src", "notebooks"]):
        base = ROOT / folder
        if not base.exists():
            continue
        files += [
            f
            for f in base.rglob("*")
            if f.suffix in {".py", ".ipynb"} and ".ipynb_checkpoints" not in f.parts
        ]
        local_modules.add(base.name)
        local_modules.update(f.stem for f in base.glob("*.py"))
        local_modules.update(d.name for d in base.iterdir() if d.is_dir())

    imports, warnings = imported_top_levels(files)
    imports -= set(sys.stdlib_module_names) | local_modules | {"__future__"}

    import_to_dists = {
        k: {norm(x) for x in v} for k, v in metadata.packages_distributions().items()
    }
    needed: dict[str, set[str]] = {}  # distribution -> import names that require it
    for name in sorted(imports):
        dists = {aliases[name]} if name in aliases else import_to_dists.get(name, set())
        if not dists:
            problems.append(
                f"MISSING: '{name}' is imported but no installed distribution provides it; "
                f"add the package to requirements.txt (or add an import-alias in pyproject.toml)"
            )
            continue
        if not dists & pins.keys():
            problems.append(
                f"MISSING: '{name}' is imported but none of {sorted(dists)} is in requirements.txt "
                f"(pin it, e.g. '{sorted(dists)[0]}==<version>')"
            )
        for d in dists:
            needed.setdefault(d, set()).add(name)

    for dist in sorted(pins.keys() - needed.keys() - ignore_unused):
        problems.append(
            f"UNUSED: '{dist}' is pinned but never imported in {', '.join(cfg.get('scan', []))}; "
            f"remove it or list it under ignore-unused in pyproject.toml"
        )

    for dist, pinned in sorted(pins.items()):
        try:
            installed = metadata.version(dist)
        except metadata.PackageNotFoundError:
            problems.append(
                f"NOT INSTALLED: '{dist}=={pinned}' (run pip install -r requirements.txt)"
            )
            continue
        if installed != pinned:
            problems.append(f"VERSION DRIFT: '{dist}' pinned {pinned} but {installed} is installed")

    for w in warnings:
        print(f"::warning::{w}")
    print(
        f"Audited {len(pins)} pinned requirements, {len(files)} source files, "
        f"{len(imports)} third-party imports."
    )
    for p in problems:
        print(f"::error::{p}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
