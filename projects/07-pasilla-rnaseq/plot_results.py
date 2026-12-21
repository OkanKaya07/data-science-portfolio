"""Validate saved Pasilla sample scores and draw the exploratory PCA chart."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parent
BLUE, TEAL, ORANGE = "#245D89", "#147D74", "#C46236"


def read_table(path: str, columns: list[str]) -> pd.DataFrame:
    """Read a nonempty report containing the required columns."""
    frame = pd.read_csv(ROOT / path)
    missing = set(columns).difference(frame.columns)
    if frame.empty or missing:
        raise ValueError(f"Empty table or missing columns in {path}: {sorted(missing)}")
    return frame


def finite(frame: pd.DataFrame, columns: list[str]) -> None:
    """Reject nonfinite coordinates before plotting."""
    if not np.isfinite(frame[columns].to_numpy(dtype=float)).all():
        raise ValueError(f"Nonfinite values in {columns}")


def decorate(fig, title: str, note: str) -> None:
    """Add the figure title, methodological note and margins."""
    fig.suptitle(title, fontsize=15, fontweight="bold", y=0.97)
    fig.text(0.5, 0.025, note, ha="center", va="bottom", fontsize=9, color="#46535D")
    fig.subplots_adjust(left=0.10, right=0.96, bottom=0.17, top=0.86)


def pasilla():
    """Validate seven unique samples and return their PCA figure and summary."""
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    data = read_table("reports/samples.csv", ["sample", "condition", "type", "PC1", "PC2"])
    finite(data, ["PC1", "PC2"])
    if len(data) != 7 or data["sample"].duplicated().any():
        raise ValueError("Pasilla PCA must contain seven distinct libraries")
    colors = {"untreated": BLUE, "treated": ORANGE}
    markers = {"single-read": "o", "paired-end": "s"}
    if not set(data.condition).issubset(colors) or not set(data.type).issubset(markers):
        raise ValueError("Unexpected Pasilla condition or read layout")
    fig, ax = plt.subplots(figsize=(9, 5.3))
    for row in data.itertuples():
        ax.scatter(row.PC1, row.PC2, color=colors[row.condition], marker=markers[row.type], s=90)
        offset = (7, -16) if row.sample == "untreated3" else (7, 7)
        ax.annotate(row.sample, (row.PC1, row.PC2), xytext=offset, textcoords="offset points", fontsize=9)
    ax.margins(x=0.20, y=0.20)
    ax.set(xlabel="PC1 score", ylabel="PC2 score")
    ax.grid(alpha=0.2)
    handles = [Line2D([], [], color=color, marker="o", linestyle="", label=condition) for condition, color in colors.items()]
    handles += [Line2D([], [], color="#46535D", marker=marker, linestyle="", label=layout) for layout, marker in markers.items()]
    ax.legend(handles=handles, loc="upper left", frameon=False, fontsize=9, ncol=2)
    decorate(fig, "07 | Pasilla RNA-seq: sample PCA", "Saved PCA scores for seven libraries; condition and read layout are both shown. Exploratory only.")
    return fig, "07-pasilla-pca.png", {"libraries": len(data), "conditions": data.condition.value_counts().to_dict()}

