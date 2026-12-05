"""Validate this project's saved reports and build its figure.

Use run.py to save or display the chart; this module does not refit models.
"""

from __future__ import annotations

import argparse

import json

from pathlib import Path

import numpy as np

import pandas as pd

ROOT = Path(__file__).resolve().parent

OUT = ROOT / "docs/visual-studio/charts"

BLUE, TEAL, ORANGE = "#245D89", "#147D74", "#C46236"


def read_table(path: str, columns: list[str]) -> pd.DataFrame:
    """Read a saved report and reject empty tables or missing required columns."""
    frame = pd.read_csv(ROOT / path)
    missing = set(columns).difference(frame.columns)
    if frame.empty or missing:
        raise ValueError(f"Empty table or missing columns in {path}: {sorted(missing)}")
    return frame


def finite(frame: pd.DataFrame, columns: list[str]) -> None:
    """Reject nonfinite numeric report values before drawing a chart."""
    if not np.isfinite(frame[columns].to_numpy(dtype=float)).all():
        raise ValueError(f"Nonfinite values in {columns}")


def decorate(fig, title: str, note: str) -> None:
    """Apply a consistent title, methodological note and margins to a figure."""
    fig.suptitle(title, fontsize=15, fontweight="bold", y=0.97)
    fig.text(0.5, 0.025, note, ha="center", va="bottom", fontsize=9, color="#46535D")
    fig.subplots_adjust(left=0.10, right=0.96, bottom=0.17, top=0.86)


def retail():
    """Validate the saved project results and return (figure, filename, check_summary)."""
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter

    data = read_table("reports/monthly_sales.csv", ["month", "revenue_gbp"])
    finite(data, ["revenue_gbp"])
    if data.month.duplicated().any() or (data.revenue_gbp < 0).any():
        raise ValueError("Monthly sales must have unique months and nonnegative revenue")
    fig, ax = plt.subplots(figsize=(9, 5.3))
    bars = ax.bar(data.month, data.revenue_gbp, color=TEAL)
    bars[-1].set_color(ORANGE)
    ax.set(xlabel="Invoice month", ylabel="Positive sales (GBP)")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value / 1e6:.1f}m"))
    ax.tick_params(axis="x", rotation=45)
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)
    decorate(
        fig,
        "01 | Retail: monthly positive sales",
        "Returns excluded from positive sales; December 2011 is a partial month.",
    )
    fig.subplots_adjust(bottom=0.28)
    return fig, "01-retail-monthly.png", {"months": len(data), "last_month": data.month.iloc[-1]}
