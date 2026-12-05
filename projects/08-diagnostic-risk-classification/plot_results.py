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


def diagnostic():
    """Validate the saved project results and return (figure, filename, check_summary)."""
    import matplotlib.pyplot as plt
    from sklearn.metrics import confusion_matrix, roc_auc_score, roc_curve

    data = read_table(
        "reports/holdout_predictions.csv",
        [
            "actual_malignant",
            "probability_malignant",
            "triage_flag",
        ],
    )
    finite(data, ["actual_malignant", "probability_malignant", "triage_flag"])
    if not data.probability_malignant.between(0, 1).all() or set(data.actual_malignant) != {0, 1}:
        raise ValueError("Diagnostic labels or probabilities are invalid")
    metrics = read_table("reports/model_metrics.csv", ["selected", "test_roc_auc"])
    selected = metrics.loc[metrics.selected.eq("yes")]
    auc = float(roc_auc_score(data.actual_malignant, data.probability_malignant))
    if (
        len(data) != 143
        or len(selected) != 1
        or not np.isclose(auc, selected.test_roc_auc.iloc[0], atol=1e-5)
    ):
        raise ValueError("Diagnostic holdout size or AUC differs from the saved report")
    matrix = confusion_matrix(data.actual_malignant, data.triage_flag, labels=[0, 1])
    expected = (
        selected[
            [
                "holdout_true_negative",
                "holdout_false_positive",
                "holdout_false_negative",
                "holdout_true_positive",
            ]
        ]
        .to_numpy()
        .reshape(2, 2)
    )
    if not np.array_equal(matrix, expected):
        raise ValueError("Confusion counts differ from the saved evaluation")
    fpr, tpr, _ = roc_curve(data.actual_malignant, data.probability_malignant)
    fig, axes = plt.subplots(1, 2, figsize=(9, 5.3))
    axes[0].plot(fpr, tpr, color=TEAL, label=f"ROC AUC = {auc:.3f}")
    axes[0].plot([0, 1], [0, 1], "--", color="#97A2AB", linewidth=1)
    axes[0].set(
        xlabel="False positive rate", ylabel="True positive rate", xlim=(0, 1), ylim=(0, 1.03)
    )
    axes[0].legend(frameon=False, loc="lower right")
    axes[0].grid(alpha=0.2)
    axes[1].imshow(matrix, cmap="Blues", vmin=0, vmax=matrix.max())
    for i in range(2):
        for j in range(2):
            axes[1].text(
                j,
                i,
                str(matrix[i, j]),
                ha="center",
                va="center",
                fontsize=17,
                color="white" if matrix[i, j] > matrix.max() / 2 else "#202932",
            )
    axes[1].set(
        xticks=[0, 1],
        yticks=[0, 1],
        xticklabels=["Benign", "Malignant"],
        yticklabels=["Benign", "Malignant"],
        xlabel="Predicted flag",
        ylabel="Actual label",
    )
    axes[1].set_title("Flags at development-selected threshold", fontsize=9.5)
    decorate(
        fig,
        "08 | Diagnostic classification: 143-row holdout",
        "Educational historical-data analysis; not clinical validation or a diagnostic tool.",
    )
    fig.subplots_adjust(wspace=0.40)
    return (
        fig,
        "08-diagnostic-holdout.png",
        {"holdout_rows": len(data), "roc_auc": auc, "confusion_matrix": matrix.tolist()},
    )
