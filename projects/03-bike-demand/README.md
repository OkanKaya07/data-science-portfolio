# Estimating daily bike rentals

[All projects](../../README.md#projects) · [Code](analyze.py) · [Model scores](reports/bike_metrics.csv) · [Predictions](reports/bike_predictions.csv)

I compared a training-mean baseline, Ridge regression and gradient boosting on **731 days** of bike rental data.

## Why I split by date

I used the first 584 days for development and kept the last 147 days for evaluation. Four expanding-window folds compare models using past dates to predict later dates. Scaling stays inside the Ridge pipeline.

I excluded `casual` and `registered` because adding them gives the target, `cnt`. Including them as inputs would give the model the answer.

Gradient boosting had the lowest validation MAE. On the later holdout, its average absolute error was **724.8 rentals per day**, compared with **1,121.6** for Ridge and **2,290.4** for the baseline.

The inputs include observed weather from the same day. This is a demand estimate using that information, not a day-ahead forecast. For forecasting, I would need weather forecasts available at the time and backtests covering more seasons.

[Fold scores](reports/bike_cv.csv) · [Split dates](reports/bike_split.json) · [Feature importance](reports/bike_importance.csv)

## Run in VS Code

Open this folder, choose Git Bash in the terminal and run:

```bash
conda env create -f environment.yml
conda activate Bike-Demand
python run.py
```

Create the environment once; on later visits, just activate it. For an existing environment, run `conda env update -f environment.yml --prune`. Choose **Bike-Demand** with **Python: Select Interpreter** too.

The default run checks saved reports and writes the chart to `results/`. Open the PNG in VS Code, or use `python run.py --show` for a figure window. To recompute the analysis from its source data, use `python run.py --refresh`. [More setup help](../../docs/vscode/git-bash-workflow.md).

![Code, terminal output and chart in VS Code](docs/vscode-environment.png)

[Notebook](vscode.ipynb) · [Plotting code](plot_results.py)

**Data:** [UCI Bike Sharing](https://doi.org/10.24432/C5W894), Fanaee-T (2013), CC BY 4.0.
