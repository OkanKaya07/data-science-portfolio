# Cleaning air-quality sensor data

[All projects](../../README.md#projects) · [Pipeline](air_quality.py) · [Daily report](reports/daily_summary.csv) · [Tests](test_air_quality.py)

I used Python and SQLite to turn the UCI sensor file into daily CO summaries. The main question was how to show a daily average when some hourly readings are missing.

## What needed cleaning

The CSV uses semicolons, decimal commas and **-200** for missing readings. I converted missing readings to `None` / SQL `NULL` while keeping real zeros.

The file contains **9,357 timestamped observations**, including **1,683 missing CO readings**. Duplicate timestamps, invalid dates and nonfinite numbers are rejected before the database is changed. Loading the same file again replaces the table rather than adding duplicate rows.

## A mean needs a count

I kept the observed mean and a second mean that requires at least **18 valid CO hours**. On 10 March 2004, six readings averaged 1.97 mg/m³, but the qualified mean stays blank. On 11 March, 23 valid hours gave 2.24 mg/m³.

The 18-hour cutoff is my analysis choice, not an air-quality standard. Gaps in the chart stay gaps; they are not zero measurements.

Five existing tests cover parsing, invalid inputs, duplicates and repeat loading. From this folder, run `python -m unittest discover -v`. Use `python air_quality.py --min-hours 20` to try another coverage threshold.

[Quality report and source hash](reports/quality_report.json)

## Run in VS Code

Open this folder, choose Git Bash in the terminal and run:

```bash
conda env create -f environment.yml
conda activate Air-Quality
python run.py
```

Create the environment once; on later visits, just activate it. For an existing environment, run `conda env update -f environment.yml --prune`. Choose **Air-Quality** with **Python: Select Interpreter** too.

The default run checks saved reports and writes the chart to `results/`. Open the PNG in VS Code, or use `python run.py --show` for a figure window. To recompute the analysis from its source data, use `python run.py --refresh`. [More setup help](../../docs/vscode/git-bash-workflow.md).

![Code, terminal output and chart in VS Code](docs/vscode-environment.png)

[Notebook](vscode.ipynb) · [Plotting code](plot_results.py)

**Data:** [UCI Air Quality](https://archive.ics.uci.edu/dataset/360/air+quality), De Vito et al. (2008). The source restricts the data to research and excludes commercial use. The code license does not change those data terms.
