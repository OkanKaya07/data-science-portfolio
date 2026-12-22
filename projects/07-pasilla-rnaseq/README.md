# Exploring Pasilla RNA-seq counts

[All projects](../../README.md#projects) · [Analysis](analyze.py) · [Sample scores](reports/samples.csv)

I compared three Pasilla knockdown libraries with four controls. This was practice in matching sample annotations, filtering counts and reading a PCA plot.

## Reading the PCA

I kept genes with at least ten counts in three libraries: **8,148 of 14,599 genes**. After library-size normalization and `log2(1 + CPM)`, I used NumPy SVD on the 500 most variable genes.

PC1 explains **52.6%** of the variation and separates the treatment groups. PC2 explains **32.1%** and separates single-read from paired-end libraries. Both annotations matter, so the plot uses color for condition and shape for read layout.

I also fitted a simple gene-wise linear model with condition and read layout. **FBgn0039155** had the largest absolute adjusted difference, **-4.2415** on the log2(1 + CPM) scale.

That is a descriptive effect, not a significant differential-expression result. There are only seven libraries. For inference I would need a count model, dispersion estimates and multiple-testing correction.

[Top 20 contrasts](reports/largest_contrasts.csv) · [Original PCA SVG](reports/pca.svg)

## Run in VS Code

Open this folder, choose Git Bash in the terminal and run:

```bash
conda env create -f environment.yml
conda activate Pasilla-RNAseq
python run.py
```

Create the environment once; on later visits, just activate it. For an existing environment, run `conda env update -f environment.yml --prune`. Choose **Pasilla-RNAseq** with **Python: Select Interpreter** too.

The default run checks saved reports and writes the chart to `results/`. Open the PNG in VS Code, or use `python run.py --show` for a figure window. To recompute the analysis from its source data, use `python run.py --refresh`. [More setup help](../../docs/vscode/git-bash-workflow.md).

![Code, terminal output and chart in VS Code](docs/vscode-environment.png)

[Notebook](vscode.ipynb) · [Plotting code](plot_results.py)

**Data:** Brooks et al. (2011), [Bioconductor pasilla](https://bioconductor.org/packages/pasilla/). The input files come from a pinned package commit and retain their original terms.
