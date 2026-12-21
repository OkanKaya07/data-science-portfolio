# Exploring leukemia expression data in R

[All projects](../../README.md#projects) · [Analysis](analyze.R) · [Summary](reports/summary.csv)

I used the preprocessed Golub data to compare ALL and AML samples: **3,051 expression features across 38 tumors**. This was practice in PCA, Welch tests and multiple-testing correction with base R.

## Two different views

For PCA, I selected the 500 most variable features and used `prcomp` with centering and scaling. Class labels only set the plot colors. PC1 explains **19.97%** and PC2 **12.41%** of the variation in those selected features.

![R PCA displayed in VS Code](../../docs/vscode/06-notebook.png)

For individual features, I ran two-sided Welch tests and applied Benjamini-Hochberg correction across all 3,051 supplied features. **695 had adjusted p < 0.05** in this cohort.

The volcano-style plot uses **AML minus ALL mean expression** on the horizontal axis and **-log10(adjusted p)** on the vertical axis. The supplied-scale mean difference is **not log2 fold change**.

![R volcano-style plot displayed in VS Code](../../docs/vscode/06-volcano.png)

PCA describes sample variation; the feature tests ask a different question. Neither establishes a biological mechanism or clinical usefulness. This is a small, already filtered dataset with no independent validation. The reported confidence intervals are nominal, not adjusted for multiple testing.

## Run with R

From the repository root, with R 4.5 or newer:

```bash
Rscript projects/06-r-bioinformatics/analyze.R
```

The analysis uses base R without extra packages. To redraw saved results in an R session:

```r
source("projects/06-r-bioinformatics/plot_results.R")
show_pca()
show_volcano()
```

The [VS Code notebook](vscode.ipynb) calls R through `Rscript` and displays the saved-report plots. [Notebook setup](../../docs/vscode/README.md).

[Feature statistics](reports/gene_statistics.csv) · [PCA scores](reports/pca_scores.csv) · [R session details](reports/sessionInfo.txt) · [R console](r-console.jpg)

**Sources:** Golub et al. (1999), [Science](https://doi.org/10.1126/science.286.5439.531); preprocessing described by Dudoit, Fridlyand and Speed (2002). Data come from [Bioconductor multtest 2.68.0](https://doi.org/10.18129/B9.bioc.multtest), LGPL. Original package/data terms still apply. [Archive hash](provenance.json).
