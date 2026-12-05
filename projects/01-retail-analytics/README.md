# Retail sales with Python and SQL

This project contains its own code, reports, Conda recipe and VS Code configuration. Open this folder directly to run it independently.

## Files and responsibilities

- `environment.yml`: Conda environment named **Retail-Analytics**.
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
conda activate Retail-Analytics
python run.py
python run.py --show
```

Create the environment once. On later visits only activate it. Conda normally stores the environment under Anaconda's `envs` directory; it does not have to live inside the project. The YAML is the portable recipe, not an installed environment. Creating it requires access to Conda channels and PyPI. The first run uses bundled saved results; it does not retrain anything.

If the terminal does not recognize `conda`, open Anaconda Prompt and run `conda init cmd.exe`, then restart the VS Code terminal. For Git Bash use `conda init bash` instead. Do not mix commands from different shell syntaxes.

## Select Python in VS Code

1. Install the Microsoft Python and Python Debugger extensions if needed.
2. Open `Ctrl+Shift+P` → **Python: Select Interpreter** → choose **Retail-Analytics**.
3. Open a new terminal; verify `python -c "import sys; print(sys.executable)"` points to that environment.
4. Run `python run.py --show`, or choose **Run project and show chart** and press `F5`.
5. **Terminal → Run Task** offers environment creation and running tasks. These use `conda run -n Retail-Analytics` so they do not depend on implicit terminal activation.

The editor's selected interpreter and an already-open terminal can differ. The executable check above is how I confirm what actually runs. No machine-specific interpreter path is committed.

## Recompute the analysis

```bat
conda activate Retail-Analytics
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

[← All projects](../../README.md#projects) · [Source code](../../sql/retail.sql) · [Results](../../reports/monthly_sales.csv)

**Tools** · Python · pandas · SQLite · Matplotlib

November 2011 had £1.50m in positive sales across 2,769 invoices. I used monthly sales, distinct order counts and average order value to check whether changes came from more orders or higher spending per order. December contains only nine days, so its smaller total cannot establish a fall in demand.

## Code and chart in VS Code

Open [retail.sql](../../sql/retail.sql) for the monthly query and [run.py](../../run.py) for cleaning and SQLite loading. Run [vscode.ipynb](vscode.ipynb) with **Run All** to check and plot the saved monthly sales table. Running the full analysis is a separate step described below; the chart notebook does not reload raw invoices. See the [VS Code setup](../../docs/vscode/README.md) for dependencies.

![Original project source in VS Code](../../docs/vscode/01-code.png)

![Retail analytics code and chart in VS Code](../../docs/vscode/01-notebook.png)

## What counts as a sale

The UCI Online Retail workbook contains 541,909 invoice lines. I used pandas to audit missing customer IDs, exact duplicates, nonpositive prices and negative quantities before calculating line values. The audit found **5,268 exact duplicates** and **135,080 rows without customer IDs**. These conditions can overlap, so the counts are not separate exclusions to add together.

After removing exact duplicates, I kept positive quantities and prices on non-cancellation invoices:

```python
sales = frame[
    (frame.Quantity > 0) & (frame.UnitPrice > 0) & ~frame.InvoiceNo.str.upper().str.startswith("C")
].copy()
```

That leaves **524,878 positive-sales lines**. Missing customer IDs stay in these totals but are excluded from customer profiles. Negative-quantity transactions are audited separately; they cannot automatically be treated as matched refunds. Removing exact duplicates is also an assumption, since identical legitimate lines could exist. The [cleaning audit](../../reports/retail_audit.json) records these choices.

I used SQLite to calculate monthly sales, distinct invoices, average order value and month-over-month growth with a CTE and `LAG`. The [query](../../sql/retail.sql#L3-L11) counts each invoice once, since counting lines as orders would give larger baskets more weight. Country-level totals show geographic concentration. All values are nominal GBP.

## Run the analysis and SQL query

2. In DB Browser for SQLite, open `data/retail.sqlite`, select **Execute SQL**, open [retail.sql](../../sql/retail.sql), and run it. The grid has 13 monthly rows. The same output is saved in [monthly_sales.csv](../../reports/monthly_sales.csv).

```sql
-- Positive sales only. Returns are audited separately by the pipeline.
-- December 2011 is incomplete and must not be compared with full months.
WITH monthly AS (
 SELECT substr(InvoiceDate, 1, 7) AS month,
        SUM(Revenue) AS revenue_gbp,
        COUNT(DISTINCT InvoiceNo) AS orders
 FROM sales GROUP BY 1
)
SELECT month, revenue_gbp, orders,
       revenue_gbp / orders AS average_order_value_gbp,
       100.0 * (revenue_gbp / LAG(revenue_gbp) OVER (ORDER BY month) - 1) AS mom_growth_pct
FROM monthly ORDER BY month;
```

I used Matplotlib to plot the monthly totals. The short final month is visible in the chart.

![Monthly sales chart](../../reports/retail_monthly.png)

The [chart script](../../plot_results.py) redraws the saved monthly table without downloading or fitting anything. From the repository root, run `python plot_results.py --project 01 --show`. December's partial coverage remains explicit in the chart.

## Reports and limits

- [SQL query](../../sql/retail.sql)
- [Monthly KPIs](../../reports/monthly_sales.csv)
- [Country sales](../../reports/country_sales.csv)
- [Cleaning audit](../../reports/retail_audit.json)
- [Measured findings](../../reports/FINDINGS.md)

These are positive sales, not profit or accounting net revenue. Costs, taxes, matched returns and adjustments are unavailable, so the totals are not enough to recommend budget changes. The first and last months also have incomplete customer observation windows.

I would add a coverage column to the monthly report and inspect non-product stock codes next. Matching returns to original invoices would be needed before describing the result as net sales.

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
