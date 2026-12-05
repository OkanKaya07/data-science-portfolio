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


def air_quality():
    """Validate the saved project results and return (figure, filename, check_summary)."""
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates

    data = read_table(
        "reports/daily_summary.csv",
        [
            "day",
            "recorded_hours",
            "valid_co_hours",
            "qualified_co_mean_mg_m3",
        ],
    )
    finite(data, ["recorded_hours", "valid_co_hours"])
    if (data.valid_co_hours < 0).any() or (data.valid_co_hours > data.recorded_hours).any():
        raise ValueError("Valid CO hours must lie between zero and recorded hours")
    dates = pd.to_datetime(data.day)
    if dates.duplicated().any() or not dates.is_monotonic_increasing:
        raise ValueError("Air-quality dates must be unique and ordered")
    # Reindex to a full calendar so any missing days also produce visible gaps.
    daily = data.assign(day=dates).set_index("day").reindex(pd.date_range(dates.min(), dates.max()))
    valid_means = data.qualified_co_mean_mg_m3.dropna()
    if valid_means.empty or not np.isfinite(valid_means).all() or (valid_means < 0).any():
        raise ValueError("Qualified CO means must be finite and nonnegative")
    fig, axes = plt.subplots(
        2, 1, figsize=(9, 5.3), sharex=True, gridspec_kw={"height_ratios": [2, 1]}
    )
    axes[0].plot(daily.index, daily.qualified_co_mean_mg_m3, color=TEAL, linewidth=1.2)
    axes[0].set(ylabel="Daily mean CO (mg/m³)")
    axes[1].plot(daily.index, daily.valid_co_hours, color=BLUE, linewidth=1)
    axes[1].axhline(18, color=ORANGE, linestyle="--", linewidth=1, label="18-hour qualification")
    axes[1].set(ylabel="Valid CO hours", xlabel="Observation date", ylim=(-0.5, 25))
    axes[1].xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    axes[1].legend(loc="lower left", frameon=False, fontsize=9)
    for ax in axes:
        ax.grid(alpha=0.2)
    decorate(
        fig,
        "05 | Air quality: daily CO and data coverage",
        "Daily means require at least 18 valid CO hours. Missing or unqualified values remain gaps.",
    )
    fig.subplots_adjust(hspace=0.12)
    return fig, "05-air-quality.png", {"days": len(data), "qualified_days": int(valid_means.size)}
