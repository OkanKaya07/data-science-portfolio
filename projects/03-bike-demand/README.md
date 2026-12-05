# Estimating daily bike rentals

This project contains its own code, reports, Conda recipe and VS Code configuration. Open this folder directly to run it independently.

## Files and responsibilities

- `environment.yml`: Conda environment named **Bike-Demand**.
- `.gitignore`: excludes caches, credentials and local raw-data/database files.
- `run.py`: validates saved reports and redraws the chart; `--refresh` recomputes analysis.
- `plot_results.py`: chart code with validation checks and function docstrings.
- `reports/`: committed historical results, so the first chart needs no download.
- `results/`: generated chart images.
- `.vscode/`: run/debug configuration and named terminal tasks.

## Create and activate the environment

Open Anaconda Prompt or a terminal where `conda --version` works. Use **File → Open Folder** in VS Code to open this exact folder, then **Terminal → New Terminal**. Check that the terminal is in this folder before running:

```bat
conda env create -f environment.yml
conda activate Bike-Demand
python run.py
python run.py --show
```

Create the environment once. On later visits only activate it. Conda normally stores the environment under Anaconda's `envs` directory; it does not have to live inside the project. The YAML is the portable recipe, not an installed environment. Creating it requires access to Conda channels and PyPI. The first run uses bundled saved results; it does not retrain anything.

If the terminal does not recognize `conda`, open Anaconda Prompt and run `conda init cmd.exe`, then restart the VS Code terminal. For Git Bash use `conda init bash` instead. Do not mix commands from different shell syntaxes.

## Select Python in VS Code

1. Install the Microsoft Python and Python Debugger extensions if needed.
2. Open `Ctrl+Shift+P` → **Python: Select Interpreter** → choose **Bike-Demand**.
3. Open a new terminal; verify `python -c "import sys; print(sys.executable)"` points to that environment.
4. Run `python run.py --show`, or choose **Run project and show chart** and press `F5`.
5. **Terminal → Run Task** offers environment creation and running tasks. These use `conda run -n Bike-Demand` so they do not depend on implicit terminal activation.

The editor's selected interpreter and an already-open terminal can differ. The executable check above is how I confirm what actually runs. No machine-specific interpreter path is committed.

## Recompute the analysis

```bat
conda activate Bike-Demand
python run.py --refresh
```

This may download the official source dataset and refit models, taking longer than the saved-report redraw. Local caches are ignored by Git. A new library version or platform can produce slightly different numerical/model results; review changes rather than overwriting reported conclusions blindly.

## Update or leave the environment

```bat
conda env update -f environment.yml --prune
conda deactivate
```

If the named environment already exists, use the update command rather than creating it again. Keep API keys and private data outside tracked files. Function explanations use real `"""docstrings"""` inside their definitions, so VS Code hover/help can display them.

## Environment check in VS Code

The terminal run below checked all seven independent environments before these files were moved into the project directories.

![Project environment and successful terminal checks](docs/vscode-environment.png)

## Analysis and findings

[← All projects](../../README.md#projects) · [Source code](../../run.py) · [Results](../../reports/bike_metrics.csv)

**Tools** · Python · pandas · scikit-learn · Matplotlib

Gradient boosting had a holdout mean absolute error of **724.8 rentals per day**, compared with **1,121.6** for Ridge regression and **2,290.4** for a training-mean baseline. I compared the models on later dates kept out of model selection, using 731 daily observations from the UCI Bike Sharing dataset.

**Scope:** The inputs include observed same-day weather. This is a conditional demand estimate. A day-ahead forecast would need weather forecasts available at prediction time and a new backtest.

## Code and chart in VS Code

Inspect the chronological split and model comparison in [run.py](../../run.py#L113-L154). Open [vscode.ipynb](vscode.ipynb) in VS Code and choose **Run All** to redraw the holdout predictions and verify their MAE against the selected model report. The notebook leaves model selection and the holdout unchanged. See the [VS Code setup](../../docs/vscode/README.md) for dependencies.

![Original project source in VS Code](../../docs/vscode/03-code.png)

![Bike demand code and chart in VS Code](../../docs/vscode/03-notebook.png)

## Keeping later dates separate

I sorted the two years of data by date with pandas. The first **584 days (80%)** are development data; the final **147 days (20%)** are the chronological holdout. It starts on **7 August 2012**, so it covers only part of the seasonal cycle.

I used four expanding-window `TimeSeriesSplit` folds on the development data to compare the training-mean baseline, standardized Ridge regression and histogram gradient boosting. Each fold trains on past observations and scores the following window. The lowest mean validation MAE selects the model before holdout evaluation. All three holdout scores are reported, without reselecting the winner from them. [Open the implementation](../../run.py#L132-L136).

```python
    for fold,(train,val) in enumerate(TimeSeriesSplit(n_splits=4).split(Xdev)):
        model.fit(Xdev.iloc[train],ydev.iloc[train])
        pred = model.predict(Xdev.iloc[val])
        folds.append({'model':name,'fold':fold+1,'mae':mean_absolute_error(ydev.iloc[val],pred), 'train_end':str(df.dteday.iloc[train[-1]].date()),'validation_start':str(df.dteday.iloc[val[0]].date())})
cv = pd.DataFrame(folds)
```

Inputs include a calendar trend, annual sine and cosine features encoded with NumPy, holidays, working-day status, temperature, humidity and wind. I excluded row identifiers and raw dates. I also excluded `casual` and `registered`: their sum equals the target, `cnt`, so including them would reveal the answer.

The Ridge preprocessing stays inside a scikit-learn pipeline:

```python
make_pipeline(StandardScaler(), Ridge(alpha=10))
```

Fitting this pipeline within each fold keeps the scaling parameters tied to that training window. Scaling the full dataset before splitting would let later observations influence preprocessing.

## Run the analysis and read the results

The shared script prints the holdout results in the Python debugger output. Gradient boosting's rounded MAE is about 725 rentals per day.

I used Matplotlib to compare observed rentals with predictions on the final holdout. Large gaps between the lines are individual misses.

![Observed and estimated rentals on the chronological holdout](../../reports/bike_holdout.png)

To redraw this comparison from the saved predictions, run `python plot_results.py --project 03 --show` from the repository root. The [plotting code](../../plot_results.py) keeps the dates in order and uses the existing holdout predictions, without selecting or fitting a model again.

The outputs include the split boundaries and predictions as well as the scores:

- [Expanding-window CV](../../reports/bike_cv.csv)
- [Holdout MAE, RMSE, R²](../../reports/bike_metrics.csv)
- [Date boundaries](../../reports/bike_split.json)
- [Predictions](../../reports/bike_predictions.csv)
- [Permutation importance](../../reports/bike_importance.csv)
- [Measured findings](../../reports/FINDINGS.md)

MAE is the average absolute daily rental error. RMSE gives more weight to large misses, while negative R² can indicate poor extrapolation. Permutation importance measures predictive sensitivity rather than causality; correlated weather and seasonal features make it harder to interpret.

## What still needs testing

This dataset covers only two years in one city. A good result on this particular holdout does not establish the same performance across seasons or cities. I would add rolling seasonal backtests and a lag-based operational baseline before using the model for staffing or inventory decisions.

For day-ahead forecasting, I would replace observed weather with forecasts available at each prediction time and repeat the evaluation.

## My VS Code workflow

Open this project folder, select its named Conda interpreter, then activate the same environment in a new terminal. After pulling tooling changes, update the existing environment with `conda env update -f environment.yml --prune`.

- **Python + Pylance:** completions, function docstrings and basic type diagnostics.
- **Jupyter:** choose this environment as the kernel when using notebooks. Notebook dependencies remain separate from the Python script workflow.
- **Ruff:** format Python on save and check serious code errors. This starting rule set is deliberately narrow; it is not a full code-quality or data-quality audit.
- **SQLTools:** local SQL connections and result grids. SQLTools is configured to use Node.js from PATH (Node.js is installed on this computer; another computer needs a supported Node.js installation).
- **Rainbow CSV:** inspect CSV columns and saved reports.
- **Terminal → Run Task:** run the project, show its chart, check code, check formatting or format Python files. Tasks explicitly use this project's Conda environment.

From an activated terminal:

```bat
python -m ruff check .
python -m ruff format --check .
python run.py --show
```

`Format Python code` changes formatting; the check tasks only report results. Where tests already exist, use **Run existing tests** or the Testing sidebar. A successful code check does not replace checking the dataset or evaluating a model.
