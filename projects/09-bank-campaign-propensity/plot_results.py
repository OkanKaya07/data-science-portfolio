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


def bank():
    """Validate the saved project results and return (figure, filename, check_summary)."""
    import matplotlib.pyplot as plt
    from matplotlib.ticker import PercentFormatter

    path = ROOT / "reports/run_summary.json"
    summary = json.loads(path.read_text(encoding="utf-8"))
    metrics = summary["holdout_metrics"]
    rates = [metrics["base_subscription_rate"], metrics["precision_at_capacity"]]
    if not all(np.isfinite(rate) and 0 <= rate <= 1 for rate in rates):
        raise ValueError("Bank subscription rates are invalid")
    if metrics["selected_rows"] > metrics["rows"] or not summary["duration_excluded"]:
        raise ValueError("Bank holdout selection or leakage exclusion is invalid")
    fig, ax = plt.subplots(figsize=(9, 5.3))
    labels = [
        f"All later holdout contacts\n(n = {metrics['rows']:,})",
        f"Selected top 15%\n(n = {metrics['selected_rows']:,})",
    ]
    bars = ax.bar(labels, rates, color=[BLUE, TEAL], width=0.55)
    ax.bar_label(bars, labels=[f"{rate:.1%}" for rate in rates], padding=6, fontweight="bold")
    ax.set(ylabel="Observed term-deposit subscription rate", ylim=(0, max(rates) + 0.15))
    ax.yaxis.set_major_formatter(PercentFormatter(1))
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)
    decorate(
        fig,
        "09 | Bank campaign: observed later-holdout subscriptions",
        "Selected contacts are part of the same holdout; this is ranking performance, not a causal uplift estimate.",
    )
    return (
        fig,
        "09-bank-holdout.png",
        {
            "holdout_rows": metrics["rows"],
            "selected_rows": metrics["selected_rows"],
            "rates": rates,
        },
    )
