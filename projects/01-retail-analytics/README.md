# Retail sales with Python and SQL

[All projects](../../README.md#projects) · [Python](analyze.py) · [SQL](sql/retail.sql) · [Monthly results](reports/monthly_sales.csv)

I used the UCI Online Retail data to look at monthly sales and order counts. This was practice in cleaning a transaction table before writing SQL summaries.

## What I counted

The file has 541,909 invoice lines. I removed exact duplicates, then kept positive quantities and prices on non-cancelled invoices. That left **524,878 positive-sales lines**. Orders are distinct invoice numbers, not row counts.

November 2011 had about **£1.50m** in positive sales across **2,769 invoices**. December only contains nine days, so comparing its total with a full month would be misleading.

A few things I kept separate:

- Missing customer IDs stay in sales totals but cannot be used for customer profiles.
- Returns are recorded separately. These totals are not net revenue or profit.
- The duplicate and missing-ID counts overlap, so I cannot add them as separate exclusions.

The monthly query uses a CTE and `LAG` to compare each month with the previous one. [The cleaning audit](reports/retail_audit.json) records the filtering counts.

## Run in VS Code

Open this folder, choose Git Bash in the terminal and run:

```bash
conda env create -f environment.yml
conda activate Retail-Analytics
python run.py
```

Create the environment once; on later visits, just activate it. For an existing environment, run `conda env update -f environment.yml --prune`. Choose **Retail-Analytics** with **Python: Select Interpreter** too.

The default run checks saved reports and writes the chart to `results/`. Open the PNG in VS Code, or use `python run.py --show` for a figure window. To recompute the analysis from its source data, use `python run.py --refresh`. [More setup help](../../docs/vscode/git-bash-workflow.md).

![Code, terminal output and chart in VS Code](docs/vscode-environment.png)

[Notebook](vscode.ipynb) · [Plotting code](plot_results.py)

**Data:** [UCI Online Retail](https://doi.org/10.24432/C5BW33), Chen (2015), CC BY 4.0.
