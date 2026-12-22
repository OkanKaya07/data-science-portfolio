# Comparing classifiers on diagnostic data

[All projects](../../README.md#projects) · [Code](analyze.py) · [Model scores](reports/model_metrics.csv) · [Run details](reports/run_summary.json)

I compared logistic regression, a random forest and a class-prior baseline on the Breast Cancer Wisconsin dataset. I focused on keeping model selection separate from the final evaluation.

## Keeping test rows separate

The data have **569 rows and 30 measurements**. I kept 143 rows as a stratified holdout and used five-fold cross-validation on the other 426. Imputation and scaling happen inside each training fold.

Logistic regression had the best development ROC AUC. I chose a threshold of **0.402** from development out-of-fold predictions by maximizing F2, which weights recall more heavily than precision.

On the holdout, ROC AUC was **0.995**. At that threshold, the model missed **two malignant cases** and flagged **one benign case**. The full confusion counts are 89 true negatives, 1 false positive, 2 false negatives and 51 true positives.

The useful lesson here is that ranking scores and threshold decisions answer different questions. These are results from one small historical split, not clinical validation. This project must not be used for diagnosis or treatment decisions.

[Holdout predictions](reports/holdout_predictions.csv) · [Existing tests](test_analyze.py)

Run `python -m unittest discover -v` from this folder to check the workflow.

## Run in VS Code

Open this folder, choose Git Bash in the terminal and run:

```bash
conda env create -f environment.yml
conda activate Diagnostic-Risk-Classification
python run.py
```

Create the environment once; on later visits, just activate it. For an existing environment, run `conda env update -f environment.yml --prune`. Choose **Diagnostic-Risk-Classification** with **Python: Select Interpreter** too.

The default run checks saved reports and writes the chart to `results/`. Open the PNG in VS Code, or use `python run.py --show` for a figure window. To recompute the analysis from its source data, use `python run.py --refresh`. [More setup help](../../docs/vscode/git-bash-workflow.md).

![Code, terminal output and chart in VS Code](docs/vscode-environment.png)

[Notebook](vscode.ipynb) · [Plotting code](plot_results.py)

**Data:** [UCI Breast Cancer Wisconsin (Diagnostic)](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic), loaded through scikit-learn.
