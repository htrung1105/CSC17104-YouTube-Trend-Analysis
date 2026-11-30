"""Các hàm vẽ dùng lại giữa các notebook.

Mỗi hàm chỉ bọc vài lệnh matplotlib/seaborn hay lặp lại (đặt nhãn, ghi số lên cột, ...)
để cell trong notebook ngắn hơn. Hàm nhận `ax` và trả lại `ax` để vẫn chỉnh tiếp được.
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


def set_style() -> None:
    """Đặt style chung cho mọi notebook."""
    plt.style.use("seaborn-v0_8-whitegrid")
    plt.rcParams["font.size"] = 10
    plt.rcParams["figure.dpi"] = 100
    pd.set_option("display.max_columns", None)
    pd.set_option("display.float_format", lambda x: f"{x:,.2f}")


def iqr_outlier_mask(s: pd.Series, k: float = 1.5) -> pd.Series:
    """True ở các dòng nằm ngoài [Q1 - k*IQR, Q3 + k*IQR]."""
    q1, q3 = s.quantile([0.25, 0.75])
    iqr = q3 - q1
    return (s < q1 - k * iqr) | (s > q3 + k * iqr)


def log_hist(values: pd.Series, ax, label: str, color: str = "#4c72b0", bins: int = 35):
    """Histogram của log10(x + 1), có đường trung vị (tính trên thang gốc)."""
    sns.histplot(np.log10(values + 1), bins=bins, kde=True, color=color, ax=ax)
    median = values.median()
    ax.axvline(np.log10(median + 1), color="black", linestyle="--", label=f"Trung vị = {median:,.0f}")
    ax.set_xlabel(f"log10({label} + 1)")
    ax.set_ylabel("Số video")
    ax.legend()
    return ax


def outlier_boxplots(df: pd.DataFrame, specs: list[tuple], n_cols: int = 3, title: str = ""):
    """Lưới boxplot. specs = [(cột, giá trị đem vẽ, nhãn trục x, màu), ...].

    Số outlier ở tiêu đề mỗi ô được đếm theo IQR trên thang gốc của cột.
    """
    n_rows = int(np.ceil(len(specs) / n_cols))
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(5 * n_cols, 3.5 * n_rows), squeeze=False)
    for ax, (col, values, xlabel, color) in zip(axes.flat, specs):
        mask = iqr_outlier_mask(df[col])
        sns.boxplot(
            x=values,
            ax=ax,
            color=color,
            fliersize=4,
            flierprops={"marker": "o", "alpha": 0.5},
        )
        ax.set_title(f"{col}: {int(mask.sum()):,} outlier IQR ({mask.mean() * 100:.2f}%)")
        ax.set_xlabel(xlabel)
    for ax in list(axes.flat)[len(specs) :]:
        ax.set_visible(False)
    if title:
        fig.suptitle(title, fontsize=13, y=1.02)
    plt.tight_layout()
    return fig


def count_bars(counts: pd.Series, ax, total: int, color: str = "#4c72b0", horizontal: bool = False):
    """Vẽ cột số lượng và ghi "n (x%)" lên từng cột; x% tính trên `total`."""
    labels = [str(i) for i in counts.index]
    pcts = counts.to_numpy() / total * 100
    if horizontal:
        # Đảo thứ tự để giá trị lớn nhất nằm trên cùng.
        ax.barh(labels[::-1], counts.to_numpy()[::-1], color=color)
        for y, (n, p) in enumerate(zip(counts.to_numpy()[::-1], pcts[::-1])):
            ax.text(n + counts.max() * 0.01, y, f"{n:,.0f} ({p:.1f}%)", va="center", fontsize=8.5)
        ax.set_xlim(0, counts.max() * 1.22)
        ax.set_xlabel("Số video")
    else:
        ax.bar(labels, counts.to_numpy(), color=color)
        for x, (n, p) in enumerate(zip(counts.to_numpy(), pcts)):
            ax.text(x, n * 1.02, f"{n:,.0f}\n({p:.1f}%)", ha="center", fontsize=8.5)
        ax.set_ylim(0, counts.max() * 1.2)
        ax.set_ylabel("Số video")
    return ax


def paired_barh(labels, left, right, names: tuple[str, str], colors=("#4C72B0", "#DD8452"), ax=None):
    """Hai thanh ngang cạnh nhau cho mỗi nhãn, dùng để so hai chỉ số của cùng một nhóm."""
    ax = ax or plt.gca()
    y = np.arange(len(labels))
    h = 0.38
    ax.barh(y - h / 2, left, h, label=names[0], color=colors[0], alpha=0.85)
    ax.barh(y + h / 2, right, h, label=names[1], color=colors[1], alpha=0.85)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.grid(axis="x", linestyle="--", alpha=0.5)
    ax.legend(loc="lower right")
    return ax


def corr_heatmap(corr: pd.DataFrame, title: str, label: str = "Spearman ρ", ax=None):
    """Heatmap ma trận tương quan, thang màu cố định từ -1 đến 1."""
    ax = ax or plt.gca()
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        vmin=-1,
        vmax=1,
        ax=ax,
        annot_kws={"size": 8},
        cbar_kws={"label": label},
    )
    ax.set_title(title)
    return ax


if __name__ == "__main__":
    # Tự kiểm tra nhanh trên dữ liệu giả: chạy được là các hàm không lỗi chữ ký.
    import matplotlib

    matplotlib.use("Agg")
    rng = np.random.default_rng(0)
    fake = pd.DataFrame({"views": rng.lognormal(5, 2, 500).round(), "likes": rng.poisson(3, 500)})
    set_style()
    assert iqr_outlier_mask(pd.Series([1, 2, 3, 4, 100])).tolist() == [False] * 4 + [True]
    log_hist(fake["views"], plt.subplots()[1], "views")
    outlier_boxplots(fake, [("views", np.log10(fake["views"] + 1), "log10(views + 1)", "#4c72b0")], n_cols=2)
    count_bars(fake["likes"].value_counts().head(5), plt.subplots()[1], len(fake))
    count_bars(fake["likes"].value_counts().head(5), plt.subplots()[1], len(fake), horizontal=True)
    paired_barh(["a", "b"], [1, 2], [2, 1], ("x", "y"), ax=plt.subplots()[1])
    corr_heatmap(fake.corr(method="spearman"), "test", ax=plt.subplots()[1])
    print("visualize.py: OK")
