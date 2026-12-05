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


def bike():
    """Validate the saved project results and return (figure, filename, check_summary)."""
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates

    data = read_table("reports/bike_predictions.csv", ["date", "actual", "predicted"])
    finite(data, ["actual", "predicted"])
    dates = pd.to_datetime(data.date)
    if not dates.is_monotonic_increasing or dates.duplicated().any():
        raise ValueError("Bike holdout dates are not unique and ordered")
    mae = float(np.abs(data.actual - data.predicted).mean())
    metrics = read_table("reports/bike_metrics.csv", ["selected_by_cv", "test_mae"])
    selected = metrics.loc[metrics.selected_by_cv.astype(str).str.lower().eq("true")]
    if len(selected) != 1 or not np.isclose(mae, selected.test_mae.iloc[0]):
        raise ValueError("Prediction MAE disagrees with the selected model report")
    fig, ax = plt.subplots(figsize=(9, 5.3))
    ax.plot(dates, data.actual, color=BLUE, label="Observed", linewidth=1.5)
    ax.plot(dates, data.predicted, color=ORANGE, label="Selected model", linewidth=1.4)
    ax.set(xlabel="Later holdout date", ylabel="Daily rentals")
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.legend(frameon=False)
    ax.grid(alpha=0.2)
    decorate(
        fig,
        "03 | Bike demand: chronological holdout",
        f"MAE = {mae:,.0f} rentals. Conditional on observed weather; not a day-ahead forecast.",
    )
    return fig, "03-bike-holdout.png", {"holdout_days": len(data), "mae_rentals": mae}
