"""Unit tests for raw data downloading/verification and baseline preprocessing."""

from __future__ import annotations

import hashlib
import io
import tempfile
import unittest
import zipfile
from pathlib import Path
from typing import Self
from unittest.mock import patch
from urllib.error import URLError

import pandas as pd

from src.download_data import ensure_raw_data
from src.preprocessing import clean_baseline_data, load_cleaned, save_cleaned


class _FakeResponse:
    """Minimal context-manager mock for urllib.request.urlopen."""

    def __init__(self, payload: bytes) -> None:
        self._payload = payload

    def __enter__(self) -> Self:
        return self

    def __exit__(self, exc_type: object, exc: object, tb: object) -> None:
        return None

    def read(self) -> bytes:
        return self._payload


class TestPreprocessing(unittest.TestCase):
    """Tests for src.preprocessing baseline cleaning and CSV round-trip loading."""

    def test_clean_baseline_data_and_roundtrip_load_cleaned(self) -> None:
        raw = pd.DataFrame(
            {
                "video_id": ["v1", "v2", "v3", "v4"],
                "url": [f"https://www.youtube.com/watch?v={vid}" for vid in ("v1", "v2", "v3", "v4")],
                "title": ["Hello &amp;#39;World&amp;#39;\r\nLine2", "   ", "Zero Views", "Zero Bitrate"],
                "description": [None, "   ", "keep", "keep"],
                "hashtags": [None, "   ", "tag1", "tag2"],
                "category": ["Nonprofits & Activis", "Music", "Music", "Gaming"],
                "codec": ["h264", "vp8", "h264", "h264"],
                "duration": [60, 120, 90, 90],
                "bitrate": [800, 1200, 500, 0],
                "bitrate(video)": [700, 1000, 400, 0],
                "height": [1280, 1920, 640, 640],
                "width": [720, 1080, 360, 360],
                "frame rate": [30.0, 29.97, 25.0, 25.0],
                "frame rate(est.)": [0.0, 29.97, 0.0, 0.0],
                "views": [100, 250, 0, 50],
                "likes": [5, 0, 0, 1],
                "comments": [1, 0, 0, 0],
            }
        )

        cleaned = clean_baseline_data(raw, verbose=False)
        self.assertEqual(len(cleaned), 2)
        self.assertEqual(cleaned["video_id"].tolist(), ["v1", "v2"])
        self.assertEqual(cleaned.loc[0, "title"], "Hello 'World'\nLine2")
        self.assertEqual(cleaned.loc[1, "title"], "")
        self.assertEqual(cleaned["description"].tolist(), ["", ""])
        self.assertEqual(cleaned["hashtags"].tolist(), ["None", "None"])
        self.assertNotIn("Nonprofits & Activis", cleaned["category"].cat.categories)
        self.assertIn("Nonprofits & Activism", cleaned["category"].cat.categories)

        with tempfile.TemporaryDirectory() as tmp_dir:
            csv_path = Path(tmp_dir) / "youtube_data_cleaned.csv"
            save_cleaned(cleaned, csv_path)
            reloaded = load_cleaned(csv_path)

        self.assertEqual(len(reloaded), 2)
        self.assertEqual(int(reloaded.isna().sum().sum()), 0)
        self.assertEqual(reloaded["description"].tolist(), ["", ""])
        self.assertEqual(reloaded["hashtags"].tolist(), ["None", "None"])
        self.assertEqual(str(reloaded["category"].dtype), "category")
        self.assertEqual(str(reloaded["codec"].dtype), "category")


class TestDownloadData(unittest.TestCase):
    """Tests for src.download_data using mocked network responses."""

    def test_ensure_raw_data_uses_existing_valid_file_without_network(self) -> None:
        payload = b"video_id,views\nabc,10\n"
        digest = hashlib.sha256(payload).hexdigest()

        with tempfile.TemporaryDirectory() as tmp_dir:
            csv_path = Path(tmp_dir) / "youtube_data.csv"
            csv_path.write_bytes(payload)
            with patch("src.download_data.urlopen") as mock_urlopen:
                resolved = ensure_raw_data(csv_path, expected_sha256=digest)

        self.assertEqual(resolved, csv_path)
        mock_urlopen.assert_not_called()

    def test_ensure_raw_data_downloads_and_extracts_zip_when_missing(self) -> None:
        csv_bytes = b"video_id,views\nxyz,42\n"
        digest = hashlib.sha256(csv_bytes).hexdigest()
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as bundle:
            bundle.writestr("youtube_data.csv", csv_bytes)
        archive_bytes = buf.getvalue()

        with tempfile.TemporaryDirectory() as tmp_dir:
            csv_path = Path(tmp_dir) / "data/raw/youtube_data.csv"
            with patch("src.download_data.urlopen", return_value=_FakeResponse(archive_bytes)):
                resolved = ensure_raw_data(csv_path, expected_sha256=digest)
            self.assertEqual(resolved, csv_path)
            self.assertEqual(csv_path.read_bytes(), csv_bytes)

    def test_ensure_raw_data_raises_manual_instructions_on_network_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            csv_path = Path(tmp_dir) / "data/raw/youtube_data.csv"
            with (
                patch("src.download_data.urlopen", side_effect=URLError("offline")),
                self.assertRaises(RuntimeError) as ctx,
            ):
                ensure_raw_data(csv_path)

        msg = str(ctx.exception)
        self.assertIn("kaggle.com/datasets/cyberevil545", msg)
        self.assertIn("youtube_data.csv", msg)
        self.assertIn("data/raw/youtube_data.csv", msg)

    def test_ensure_raw_data_raises_manual_instructions_on_checksum_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            csv_path = Path(tmp_dir) / "youtube_data.csv"
            csv_path.write_bytes(b"corrupted")
            with self.assertRaises(RuntimeError) as ctx:
                ensure_raw_data(csv_path, expected_sha256="0" * 64)

        msg = str(ctx.exception)
        self.assertIn("SHA-256", msg)
        self.assertIn("kaggle.com/datasets/cyberevil545", msg)


if __name__ == "__main__":
    unittest.main()
