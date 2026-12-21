# VS Code, Conda and Git Bash

[All projects](../../README.md#projects) · [Screenshots](project-gallery.md)

## Open one project

Clone this repository, then use **File → Open Folder** to open the project you want under **projects/**. Each of the seven Python folders contains its own environment.yml, README, .gitignore and VS Code configuration. Open the project folder directly for its F5 and terminal tasks. R and Excel keep their own instructions.

## Create once, activate each session

Choose **Git Bash** in **Terminal → New Terminal**. For Retail Analytics:

```bash
conda env create -f environment.yml
conda activate Retail-Analytics
python -c "import sys; print(sys.executable)"
python run.py
```

Use the environment name in your project's recipe; it differs for each project. If it already exists, use `conda env update -f environment.yml --prune`. Do not create a second environment with a different name. The environment is stored by Conda outside the source folder; environment.yml describes how to rebuild it.

If Conda is not recognized or activation requests initialization, run `conda init bash` once from Anaconda Prompt, close existing terminals and reopen Git Bash. For a temporary session with Anaconda installed in its usual location, run `source ~/anaconda3/etc/profile.d/conda.sh` before activation. Adapt that path if your installation is elsewhere.

## Select the interpreter and inspect the figure

Use **Python: Select Interpreter** and select the same named environment. This controls editor features and debugging; the executable check above verifies the terminal separately.

The default `python run.py` validates the committed report tables and saves a PNG under `results/`. Click that PNG in Explorer to open it inside VS Code. For a separate interactive figure window, use `python run.py --show`. **Run project and show chart** is also available with F5 when this individual project folder is open.

The saved-report view does not download raw data or refit models. `python run.py --refresh` explicitly recomputes the original analysis first; check source terms, network access and each project's assumptions before using it. Historical results are examples, not production deployments.

Use `conda deactivate` when finished; activating another project's environment changes the Python and libraries available to the terminal.

## Publish a specific change

Review the diff, stage related files, commit and push from the integrated Git Bash terminal. Replace the example paths with the files you actually changed:

```bash
git status --short
git diff -- projects/01-retail-analytics/README.md
git add projects/01-retail-analytics/README.md
git commit -m "Updated the retail setup instructions"
git push origin main
git status -sb
```

Installed environments, downloaded raw data, credentials and local caches stay out of Git. A clean final status and matching local/remote commit confirm that the upload finished. Screenshots in the gallery show real saved-report runs and the resulting charts in VS Code.
