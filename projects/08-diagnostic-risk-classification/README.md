# Diagnostic risk classification

This project contains its own code, reports, Conda recipe and VS Code configuration. Open this folder directly to run it independently.

## Files and responsibilities

- `environment.yml`: Conda environment named **Diagnostic-Risk-Classification**.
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
conda activate Diagnostic-Risk-Classification
python run.py
python run.py --show
```

Create the environment once. On later visits only activate it. Conda normally stores the environment under Anaconda's `envs` directory; it does not have to live inside the project. The YAML is the portable recipe, not an installed environment. Creating it requires access to Conda channels and PyPI. The first run uses bundled saved results; it does not retrain anything.

If the terminal does not recognize `conda`, open Anaconda Prompt and run `conda init cmd.exe`, then restart the VS Code terminal. For Git Bash use `conda init bash` instead. Do not mix commands from different shell syntaxes.

## Select Python in VS Code

1. Install the Microsoft Python and Python Debugger extensions if needed.
2. Open `Ctrl+Shift+P` → **Python: Select Interpreter** → choose **Diagnostic-Risk-Classification**.
3. Open a new terminal; verify `python -c "import sys; print(sys.executable)"` points to that environment.
4. Run `python run.py --show`, or choose **Run project and show chart** and press `F5`.
5. **Terminal → Run Task** offers environment creation and running tasks. These use `conda run -n Diagnostic-Risk-Classification` so they do not depend on implicit terminal activation.

The editor's selected interpreter and an already-open terminal can differ. The executable check above is how I confirm what actually runs. No machine-specific interpreter path is committed.

## Recompute the analysis

```bat
conda activate Diagnostic-Risk-Classification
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

[← All projects](../../README.md#projects) · [Source code](analyze.py) · [Model comparison](reports/model_metrics.csv) · [Run record](reports/run_summary.json)

**Tools:** Python, pandas, NumPy and scikit-learn

I compared a class-prior baseline, scaled logistic regression and a random forest. Logistic regression had the best development cross-validation ROC AUC. With an F2 threshold chosen from development predictions, it missed **2 malignant cases** and flagged **1 benign case** on the 143-row holdout.

> This is an educational analysis of a small historical dataset. It is not a clinical tool and must not be used for diagnosis, screening or treatment decisions.

## Code and chart in VS Code

Start with [analyze.py](analyze.py) to inspect development-only model and threshold selection. In VS Code, **Run All** in [vscode.ipynb](vscode.ipynb) checks the 143 held-out predictions, reconciles confusion counts and redraws the ROC curve. It does not choose a new threshold or refit the model. See the [VS Code setup](../../docs/vscode/README.md) for dependencies.

![Original project source in VS Code](../../docs/vscode/08-code.png)

![Diagnostic risk classification code and chart in VS Code](../../docs/vscode/08-notebook.png)

## How I kept the holdout separate

The Breast Cancer Wisconsin (Diagnostic) data come from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic), loaded through `sklearn.datasets.load_breast_cancer`. There are **569 observations**, **30 numeric measurements**, **212 malignant** and **357 benign** cases. I recoded the scikit-learn target so `1` means malignant instead of `0`. No patient identifiers are present or added.

I first reserved a stratified **25% holdout (143 rows)**. On the remaining **426 rows**, I compared the three candidates using five shuffled stratified folds. Imputation and scaling stay inside each pipeline, so they are fitted on each fold's training rows.

I selected the model by mean cross-validated ROC AUC, then chose its threshold using only development out-of-fold probabilities. The threshold maximizes **F2**, which gives recall more weight than precision. I evaluated the selected pipeline on the holdout once. The script uses seed `42` and checks that development and holdout rows do not overlap.

## Scores and error counts

| Model | Development CV ROC AUC (mean ± SD) | Development CV average precision | Development CV balanced accuracy |
|---|---:|---:|---:|
| Class-prior baseline | 0.500 ± 0.000 | 0.373 | 0.500 |
| Scaled logistic regression | **0.991 ± 0.011** | **0.990** | **0.964** |
| Random forest | 0.988 ± 0.008 | 0.986 | 0.952 |

The selected logistic-regression pipeline used an out-of-fold threshold of **0.402**. Its untouched holdout results were:

| Measure | Result |
|---|---:|
| ROC AUC | 0.995 |
| Average precision | 0.993 |
| Balanced accuracy | 0.976 |
| Malignant recall | 0.962 |
| Malignant precision | 0.981 |
| F2 | 0.966 |

The confusion counts were **89 true negatives, 1 false positive, 2 false negatives and 51 true positives**. These describe one split, not a performance guarantee. ROC AUC measures ranking; the threshold determines the flags and errors.

## What these results leave open

This small historical dataset may not represent current patients, devices, populations or clinical workflows. Measurements and diagnoses omit decision-making context and cannot establish causality or treatment benefit.

Model and threshold selection use the same development set. The holdout provides a separate evaluation, but not external validation. These high scores apply to this dataset and split, not clinical performance. A real review system would need externally validated thresholds based on error costs, plus calibration and subgroup monitoring.

| File | Contents |
|---|---|
| [model_metrics.csv](reports/model_metrics.csv) | Cross-validation results for all candidates and the selected model's single holdout evaluation |
| [holdout_predictions.csv](reports/holdout_predictions.csv) | Holdout row index, true class, malignant probability and threshold flag |
| [run_summary.json](reports/run_summary.json) | Source, split size, package versions, threshold and evaluation values |

The screenshots show the [pipeline code](analyze.py), saved comparison and debugger metrics.

## Holdout chart

The chart below uses the saved holdout labels, probabilities and flags. It makes the ranking and classification errors visible while keeping model and threshold selection separate from this display. These remain results from one historical split, not clinical validation.

From the repository root, run `python plot_results.py --project 08 --show`. The [plotting script](../../plot_results.py) reads [holdout_predictions.csv](reports/holdout_predictions.csv); it does not refit a classifier or tune a threshold on the holdout.

## Run it

```sh
cd projects/08-diagnostic-risk-classification
conda env create -f environment.yml
conda activate Diagnostic-Risk-Classification
python -m unittest discover -s . -p 'test_*.py' -v
python analyze.py
```

The script writes all reported outputs. Floating-point values may differ slightly on another platform or library release.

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
