# Grouping customers by purchase history

[All projects](../../README.md#projects) · [Code](analyze.py) · [Group profiles](reports/segment_profiles.csv)

I reused the retail data to group customers by recency, frequency and spending. I wanted to see the profiles behind the cluster numbers rather than just draw a scatter plot.

## Clustering notes

There are **4,338 identified customers**. For each one, I calculated days since the last purchase, distinct orders and total positive spending. Anonymous purchases cannot be assigned to these groups.

I applied `log1p` and standard scaling before K-means because spending varies a lot between customers. I compared k=2 through k=6 using silhouette scores; the selected result has two groups.

- **1,652 customers:** 84.95% of identified-customer positive sales, with a median of six orders.
- **2,686 customers:** the remaining 15.05%, with a median of one order.

Changing the random seed gave an adjusted Rand index of **0.998**. That checks initialization on the same data, not whether the groups stay stable over time. Cluster IDs are arbitrary, and historical spending is not lifetime value.

Next I would compare membership at different monthly snapshots. [Cluster selection](reports/cluster_selection.csv) and [seed comparison](reports/segment_validation.json) are saved with the results.

## Run in VS Code

Open this folder, choose Git Bash in the terminal and run:

```bash
conda env create -f environment.yml
conda activate Customer-Segmentation
python run.py
```

Create the environment once; on later visits, just activate it. For an existing environment, run `conda env update -f environment.yml --prune`. Choose **Customer-Segmentation** with **Python: Select Interpreter** too.

The default run checks saved reports and writes the chart to `results/`. Open the PNG in VS Code, or use `python run.py --show` for a figure window. To recompute the analysis from its source data, use `python run.py --refresh`. [More setup help](../../docs/vscode/git-bash-workflow.md).

![Code, terminal output and chart in VS Code](docs/vscode-environment.png)

[Notebook](vscode.ipynb) · [Plotting code](plot_results.py)

**Data:** [UCI Online Retail](https://doi.org/10.24432/C5BW33), Chen (2015), CC BY 4.0.
