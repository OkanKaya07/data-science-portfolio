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


def segments():
    """Validate the saved project results and return (figure, filename, check_summary)."""
    import matplotlib.pyplot as plt
    from matplotlib.ticker import StrMethodFormatter

    data = read_table("reports/segment_profiles.csv", ["cluster", "customers", "median_spend_gbp"])
    finite(data, ["customers", "median_spend_gbp"])
    if int(data.customers.sum()) != 4338 or (data.customers <= 0).any():
        raise ValueError("Customer profile totals no longer match the saved analysis")
    fig, axes = plt.subplots(1, 2, figsize=(9, 5.3))
    labels = [f"Cluster {value}" for value in data.cluster]
    for ax, column, ylabel in zip(
        axes, ["customers", "median_spend_gbp"], ["Customers", "Median customer spend (GBP)"]
    ):
        bars = ax.bar(labels, data[column], color=[BLUE, TEAL][: len(data)])
        ax.bar_label(bars, labels=[f"{value:,.0f}" for value in data[column]], padding=4)
        ax.set(ylabel=ylabel, ylim=(0, data[column].max() * 1.18))
        ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
        ax.grid(axis="y", alpha=0.2)
        ax.set_axisbelow(True)
    decorate(
        fig,
        "02 | Customer segmentation: two RFM profiles",
        "Cluster numbers are arbitrary labels; these profiles describe historical customers.",
    )
    fig.subplots_adjust(wspace=0.40)
    return (
        fig,
        "02-customer-profiles.png",
        {"clusters": len(data), "customers": int(data.customers.sum())},
    )
