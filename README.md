# Hi, I’m Okan 👋

I’m an Industrial Mathematics MSc student at TU Dortmund and a Mathematics graduate from Yeditepe University, where I finished first in my department. This portfolio is where I practise turning raw data into reports and models whose results I can check and explain.

My main interests are data analytics, data engineering and AI. I’m looking for a working student role in Dortmund and the surrounding NRW area, for 15–20 hours per week alongside my studies. Expected graduation: June 2028.

[Portfolio website](https://okankaya07.github.io/) · [LinkedIn](https://www.linkedin.com/in/okan-kaya-708a2a279) · [Email](mailto:okankaya0207@gmail.com)

## Start here

Start with the three projects below: SQL reporting, a Python validation pipeline and an Excel dashboard. They show how I handle incomplete records, define calculations and compare reported totals with their inputs. These are personal projects using historical datasets; they do not represent deployed business systems or measured commercial impact.

<table>
<tr>
<td width="33%" valign="top"><a href="projects/01-retail-analytics/README.md"><strong>Retail sales · SQL &amp; Python</strong></a><br><a href="projects/01-retail-analytics/README.md"><img src="reports/retail_monthly.png" alt="Monthly positive retail sales" width="280"></a><br>541,909 invoice lines audited; a SQLite CTE and LAG track monthly sales, orders and average order value.<br><a href="sql/retail.sql">SQL query</a> · <a href="reports/monthly_sales.csv">Results</a></td>
<td width="33%" valign="top"><a href="projects/05-python-air-quality/README.md"><strong>Air quality · Python ETL &amp; SQLite</strong></a><br><a href="projects/05-python-air-quality/README.md"><img src="docs/visual-studio/05-chart.jpg" alt="Daily CO averages and valid-hour coverage" width="280"></a><br>9,357 sensor observations with explicit missing-value handling, duplicate rejection and five pipeline tests.<br><a href="projects/05-python-air-quality/air_quality.py">Pipeline</a> · <a href="projects/05-python-air-quality/test_air_quality.py">Tests</a></td>
<td width="33%" valign="top"><a href="projects/04-excel-bike-operations/README.md"><strong>Bike operations · Excel</strong></a><br><a href="projects/04-excel-bike-operations/README.md"><img src="projects/04-excel-bike-operations/excel-charts.jpg" alt="Excel bike dashboard with year and day-type filters" width="280"></a><br>731 daily records, year and day-type filters, and formulas checked across all nine selections.<br><a href="projects/04-excel-bike-operations/bike_operations.xlsx">Workbook</a> · <a href="projects/04-excel-bike-operations/verification.json">Checks</a></td>
</tr>
</table>

For machine learning, [Bank Campaign Propensity](projects/09-bank-campaign-propensity/README.md) shows a different set of decisions: excluding post-call information, validating on later records and reporting a fixed 15% selection policy. The later holdout has a different subscription rate from the development period, so the README discusses that change rather than treating the result as a guaranteed business gain.

To run one Python project, open its own [project folder](projects) and follow its README. Each has a named Conda environment, `environment.yml`, documented functions, `.gitignore` and VS Code instructions.

## Projects

| Project | Tools | What to look for | Open |
|---|---|---|---|
| [Retail sales](projects/01-retail-analytics/README.md) | Python · pandas · SQLite · Matplotlib | Monthly positive sales and order counts | [Code](sql/retail.sql) · [Output](reports/monthly_sales.csv) |
| [Customer segmentation](projects/02-customer-segmentation/README.md) | Python · pandas · NumPy · scikit-learn | Compare recency, frequency and spend | [Code](projects/02-customer-segmentation/analyze.py) · [Output](projects/02-customer-segmentation/reports/segment_profiles.csv) |
| [Bike rental demand](projects/03-bike-demand/README.md) | Python · pandas · scikit-learn · Matplotlib | Evaluate demand estimates on later dates | [Code](projects/03-bike-demand/analyze.py) · [Output](projects/03-bike-demand/reports/bike_metrics.csv) |
| [Excel operations](projects/04-excel-bike-operations/README.md) | Excel · SUMIFS · COUNTIFS · JavaScript | Filter demand by year and day type; inspect formulas and reconciled totals | [Code](projects/04-excel-bike-operations/build_workbook.mjs) · [Output](projects/04-excel-bike-operations/bike_operations.xlsx) |
| [Air-quality pipeline](projects/05-python-air-quality/README.md) | Python standard library · SQLite · unittest | Keep missing readings visible in daily summaries | [Code](projects/05-python-air-quality/air_quality.py) · [Output](projects/05-python-air-quality/reports/daily_summary.csv) |
| [Leukemia expression](projects/06-r-bioinformatics/README.md) | Base R · Welch tests · PCA | Explore variation across 38 tumor samples | [Code](projects/06-r-bioinformatics/analyze.R) · [Output](projects/06-r-bioinformatics/reports/summary.csv) |
| [Pasilla RNA-seq](projects/07-pasilla-rnaseq/README.md) | Python · pandas · NumPy | Compare condition and read-layout patterns | [Code](projects/07-pasilla-rnaseq/analyze.py) · [Output](projects/07-pasilla-rnaseq/reports/samples.csv) |
| [Diagnostic risk classification](projects/08-diagnostic-risk-classification/README.md) | Python · pandas · scikit-learn | Leakage-aware classification with a development-set threshold and untouched holdout | [Code](projects/08-diagnostic-risk-classification/analyze.py) · [Output](projects/08-diagnostic-risk-classification/reports/model_metrics.csv) |
| [Bank campaign propensity](projects/09-bank-campaign-propensity/README.md) | Python · pandas · scikit-learn | Rank pre-contact subscription propensity with earlier-to-later validation and a fixed capacity policy | [Code](projects/09-bank-campaign-propensity/analyze.py) · [Output](projects/09-bank-campaign-propensity/reports/model_comparison.csv) |
## About my studies

My current courses cover deep learning, optimization, simulation techniques, numerical linear algebra and numerical methods for PDEs. My Mathematics senior project explored fractals with Python. Earlier preparatory biotechnology coursework also gave me context for the expression-data analyses in this collection.

Outside my studies, I prepared Excel application and enrollment reports and maintained Salesforce records at Yeditepe University's International Office during June–August 2026. I'm now extending my SQL practice in [My Data Engineering Journey](https://github.com/OkanKaya07/my-data-engineering-journey), with MotherDuck notebooks and English notes.

## Run locally

Use the [VS Code and Git Bash guide](docs/vscode/git-bash-workflow.md) for environment setup, opening charts and publishing changes. [Browse the project screenshots](docs/vscode/project-gallery.md).

Each of the seven Python projects has its own folder, named Conda environment, `environment.yml`, `.gitignore` and VS Code run configuration. Choose a project below and follow its README; you do not need to install every project's dependencies together.

| Project | Environment and setup |
|---|---|
| Retail analytics | [Retail-Analytics](projects/01-retail-analytics/README.md) |
| Customer segmentation | [Customer-Segmentation](projects/02-customer-segmentation/README.md) |
| Bike demand | [Bike-Demand](projects/03-bike-demand/README.md) |
| Pasilla RNA-seq | [Pasilla-RNAseq](projects/07-pasilla-rnaseq/README.md) |
| Air quality | [Air-Quality](projects/05-python-air-quality/README.md) |
| Diagnostic risk classification | [Diagnostic-Risk-Classification](projects/08-diagnostic-risk-classification/README.md) |
| Bank campaign propensity | [Bank-Campaign-Propensity](projects/09-bank-campaign-propensity/README.md) |

For example, from the repository root:

```bash
cd projects/01-retail-analytics
conda env create -f environment.yml
conda activate Retail-Analytics
python run.py
```

Open that project folder in VS Code and choose its matching environment with **Python: Select Interpreter**. Run `python run.py --show` to view its chart. The default run redraws saved analysis results; `python run.py --refresh` downloads the source data and recomputes the analysis. Each project's README explains its data, commands and checks, with VS Code screenshots showing Git Bash runs and saved charts. If the environment already exists, use `conda env update -f environment.yml --prune` instead of creating it again.

The Excel workbook and R projects retain their own setup instructions on their project pages. The [existing VS Code notebooks](docs/vscode/README.md) remain available as another way to explore the original analyses; their notebook-specific dependencies and R requirements are described there.

The repository-level `run.py` is the original combined pipeline for projects 1–3. The independent folders above are the starting point for running one Python project at a time.

I keep reports, charts, the Excel workbook and source hashes in Git. Installed Conda environments, raw archives, caches and local databases stay on your computer; GitHub contains the environment recipes needed to recreate the setup. The tests use small constructed cases to check edge cases; the reported analysis results come from the real source data. Do not load pickle caches from third parties.

## Evidence and reproducibility

- [Source provenance](data/provenance.json): original URLs and archive hashes.
- [Generated findings](reports/FINDINGS.md): measured outputs from a full local run.
- [SQL](sql/retail.sql): monthly revenue, average order value, and month-over-month change.
- [Pipeline](run.py): download, cleaning, analysis, training, and export.
- [Tests](tests/test_outputs.py): reconciliation, leakage checks, split integrity, and output validation.
- [Air-quality CI](.github/workflows/air-quality-tests.yml): five standard-library pipeline tests on relevant pushes and pull requests, without downloading source data.

I use checks and fixed random seeds to make changes in the results easier to spot. The main dependencies are pinned, and `environment.txt` records the versions used for the local run. Small numerical differences across library versions or hardware are still possible.

## Data sources and attribution

1. Chen, D. (2015). **Online Retail**. UCI Machine Learning Repository. [Dataset](https://archive.ics.uci.edu/dataset/352/online+retail), [DOI: 10.24432/C5BW33](https://doi.org/10.24432/C5BW33). Real UK retail transactions, December 2010–December 2011.
2. Fanaee-T, H. (2013). **Bike Sharing**. UCI Machine Learning Repository. [Dataset](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset), [DOI: 10.24432/C5W894](https://doi.org/10.24432/C5W894). Capital Bikeshare observations, 2011–2012.

These two datasets are distributed by UCI under CC BY 4.0. Derived data and charts retain that attribution. The air-quality and Golub projects document their own source terms in their READMEs: the air-quality source explicitly excludes commercial use, and the Bioconductor package is LGPL. Original project code is MIT licensed; third-party data are not relicensed as MIT. These historical datasets demonstrate methods and do not describe current conditions.

## Portfolio notes

The project explanations take presentation inspiration from [Luke Barousse's Python Data Analytics Course](https://github.com/lukebarousse/Python_Data_Analytics_Course/tree/main/3_Project). The data, code and results for this portfolio are linked above.

For each analysis, I link the scripts, data sources and outputs and explain the assumptions that affect the interpretation. AI tools are part of my coding and documentation workflow; the source files and validation checks are available for review.

Türkçe: Bu repo gerçek verilerle hazırlanmış dokuz proje içerir. Excel, Python, SQL, makine öğrenmesi ve R biyoinformatik çalışmalarında ne yaptığımı, sonuçları ve sınırlamaları İngilizce anlattım.
