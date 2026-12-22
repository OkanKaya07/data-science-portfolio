# Ranking bank campaign responses

[All projects](../../README.md#projects) · [Code](analyze.py) · [Model comparison](reports/model_comparison.csv) · [Run details](reports/run_summary.json)

I used the UCI Bank Marketing data to rank subscription scores before a call. I kept the selection size fixed at 15% so I could compare the selected contacts with the later holdout.

## The part that matters

Call duration is only known after the call, so I left it out. I also converted `campaign` to the number of earlier contacts and treated `pdays = 999` as no previous contact.

The file has **41,188 contacts**. I used the earlier 80% for development, with expanding-window validation, and kept the later **8,238 rows** for evaluation. Logistic regression had the highest mean validation average precision, although the fold results were modest and variable.

The top 15% contained **736 subscriptions among 1,236 contacts**, or **59.5%**, compared with **30.8%** across the holdout. This shows how subscriptions were concentrated in the ranking; it does not measure extra subscriptions caused by calling people.

The subscription rate changed from **6.4%** in development to **30.8%** in the holdout. That shift matters when interpreting the scores. I would check calibration and performance on another period before using them beyond this exercise.

[Fold results](reports/fold_metrics.csv) · [Selected holdout rows](reports/holdout_targeted_contacts.csv) · [Existing tests](test_analyze.py)

Run `python -m unittest discover -v` from this folder to check the workflow.

## Run in VS Code

Open this folder, choose Git Bash in the terminal and run:

```bash
conda env create -f environment.yml
conda activate Bank-Campaign-Propensity
python run.py
```

Create the environment once; on later visits, just activate it. For an existing environment, run `conda env update -f environment.yml --prune`. Choose **Bank-Campaign-Propensity** with **Python: Select Interpreter** too.

The default run checks saved reports and writes the chart to `results/`. Open the PNG in VS Code, or use `python run.py --show` for a figure window. To recompute the analysis from its source data, use `python run.py --refresh`. [More setup help](../../docs/vscode/git-bash-workflow.md).

![Code, terminal output and chart in VS Code](docs/vscode-environment.png)

[Notebook](vscode.ipynb) · [Plotting code](plot_results.py)

**Data:** Moro, Rita and Cortez (2014), [UCI Bank Marketing](https://doi.org/10.24432/C5K306).
