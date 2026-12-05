# Customer groups from purchase history

This project contains its own code, reports, Conda recipe and VS Code configuration. Open this folder directly to run it independently.

## Files and responsibilities

- `environment.yml`: Conda environment named **Customer-Segmentation**.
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
conda activate Customer-Segmentation
python run.py
python run.py --show
```

Create the environment once. On later visits only activate it. Conda normally stores the environment under Anaconda's `envs` directory; it does not have to live inside the project. The YAML is the portable recipe, not an installed environment. Creating it requires access to Conda channels and PyPI. The first run uses bundled saved results; it does not retrain anything.

If the terminal does not recognize `conda`, open Anaconda Prompt and run `conda init cmd.exe`, then restart the VS Code terminal. For Git Bash use `conda init bash` instead. Do not mix commands from different shell syntaxes.

## Select Python in VS Code

1. Install the Microsoft Python and Python Debugger extensions if needed.
2. Open `Ctrl+Shift+P` → **Python: Select Interpreter** → choose **Customer-Segmentation**.
3. Open a new terminal; verify `python -c "import sys; print(sys.executable)"` points to that environment.
4. Run `python run.py --show`, or choose **Run project and show chart** and press `F5`.
5. **Terminal → Run Task** offers environment creation and running tasks. These use `conda run -n Customer-Segmentation` so they do not depend on implicit terminal activation.

The editor's selected interpreter and an already-open terminal can differ. The executable check above is how I confirm what actually runs. No machine-specific interpreter path is committed.

## Recompute the analysis

```bat
conda activate Customer-Segmentation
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

[← All projects](../../README.md#projects) · [Source code](../../run.py) · [Results](../../reports/segment_profiles.csv)

**Tools** · Python · pandas · NumPy · scikit-learn · Matplotlib

Of the 4,338 identified customers, a group of 1,652 accounts for **84.95% of identified-customer positive sales** and has a median of six orders. The other 2,686 customers account for **15.05%** and have a median of one order. I used recency, frequency and spending to build these groups, then compared their profiles and agreement across two random seeds.

## Code and chart in VS Code

The RFM construction, scaling and clustering are in [run.py](../../run.py#L87-L110). In VS Code, open [vscode.ipynb](vscode.ipynb), select your Python kernel and choose **Run All**. It checks the 4,338-customer total and plots the saved group sizes and median spending, without fitting K-means again. See the [VS Code setup](../../docs/vscode/README.md) for dependencies.

![Original project source in VS Code](../../docs/vscode/02-code.png)

![Customer segmentation code and chart in VS Code](../../docs/vscode/02-notebook.png)

## Building the customer table

I kept identified customers from the cleaned positive-sales table and calculated one RFM record per customer:

- **Recency:** days since the last purchase, measured at a snapshot one day after the final observed sales date.
- **Frequency:** distinct invoice count.
- **Monetary value:** total positive spend in GBP.

Anonymous orders remain in the retail sales project but cannot be assigned to a customer here. The sales shares above therefore refer only to identified customers.

Large spending values can dominate raw Euclidean distances. I used NumPy `log1p` and scikit-learn `StandardScaler` on all three features before K-means, then kept the profile summaries in their original units. Each candidate from k=2 through k=6 uses 20 initializations. The highest silhouette score on a seeded sample of up to 2,000 customers selects k. [Open the implementation](../../run.py#L92-L98).

```python
scaled = StandardScaler().fit_transform(np.log1p(rfm[features]))
candidates = []
for k in range(2, 7):
    model = KMeans(n_clusters=k, n_init=20, random_state=42).fit(scaled)
    candidates.append(
        {
            "k": k,
            "silhouette": float(
                silhouette_score(
                    scaled, model.labels_, sample_size=min(2000, len(rfm)), random_state=42
                )
            ),
        }
    )
scores = pd.DataFrame(candidates)
k = int(scores.loc[scores.silhouette.idxmax(), "k"])
```

## Reading the result

The selected solution has two groups. Their IDs are arbitrary: the [profile table](../../reports/segment_profiles.csv), including median recency, frequency, spending and sales share, gives the labels meaning.

The adjusted Rand index is **0.998** when comparing the final clustering with another random seed. This is close agreement for initialization on the same data; it does not test month-to-month stability or show that a campaign would increase purchases. Silhouette is also a geometric measure, not a business outcome.

I used Matplotlib to plot recency against log spending. Frequency also affects clustering, so overlap in this two-dimensional view does not necessarily contradict the result.

![Customer clusters by purchase recency and spending](../../reports/customer_segments.png)

The profile comparison below uses the saved group summaries, so customer counts and spending can be read alongside the scatter plot. It does not assign new customers to clusters or refit K-means. Run `python plot_results.py --project 02 --show` from the repository root; the plotting code is in [plot_results.py](../../plot_results.py).

## Reproduce and inspect

- [Cluster selection](../../reports/cluster_selection.csv)
- [Segment profiles](../../reports/segment_profiles.csv)
- [Validation](../../reports/segment_validation.json)
- [Measured findings](../../reports/FINDINGS.md)

## Before using the groups

Historical spending is not lifetime value, and recency alone does not prove churn. The groups depend on a limited historical window, outliers, wholesale customers and the exclusion of returns. I would compare alternative scaling, return-adjusted spending and membership at monthly snapshots before deployment.

Possible tests include retention messages for high-value customers, onboarding for recent low-frequency buyers and win-back messages for inactive customers, after inspecting the profiles. A randomized holdout would be needed to measure whether those actions create additional purchases.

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
