"""Additional workbook charts for the VS Code notebooks (the XLSX stays native Excel)."""
from pathlib import Path

import matplotlib.pyplot as plt
import openpyxl
import pandas as pd

ROOT = Path(__file__).resolve().parent


def excel_dashboard():
    """Reconcile the workbook's actual source rows and redraw its comparisons."""
    path = ROOT / "projects/04-excel-bike-operations/bike_operations.xlsx"
    workbook = openpyxl.load_workbook(path, data_only=True)
    rows = list(workbook["Daily source"].values)
    frame = pd.DataFrame([row[:10] for row in rows[5:] if row[0] is not None],
                         columns=list(rows[4][:10]))
    assert len(frame) == 731 and frame["Total"].sum() == 3292679
    assert (frame["Casual"] + frame["Registered"] == frame["Total"]).all()
    assert frame["Total"].sum() == workbook["Dashboard"]["B9"].value
    selected = frame.loc[(frame["Year"] == 2012) & (frame["Working day"] == 1)]
    assert len(selected) == 250 and selected["Total"].sum() == 1436146
    figure, axes = plt.subplots(1, 3, figsize=(11, 4))
    selected.groupby("Month")["Total"].mean().plot.bar(ax=axes[0], color="#147D74")
    axes[0].set(title="Monthly daily average", ylabel="Rentals per day")
    selected[["Casual", "Registered"]].sum().plot.bar(ax=axes[1], color=["#245D89", "#147D74"], rot=0)
    axes[1].set(title="User types", ylabel="Rentals")
    selected.groupby("Weather code")["Total"].mean().plot.bar(ax=axes[2], color="#C46236", rot=0)
    axes[2].set(title="Weather: association only", ylabel="Rentals per day")
    figure.suptitle("04 | Excel source cross-check: 2012 working days", fontweight="bold")
    figure.tight_layout()
    workbook.close()
    return figure, {"all_days": len(frame), "all_rentals": int(frame["Total"].sum()),
                    "selected_days": len(selected), "selected_rentals": int(selected["Total"].sum())}
