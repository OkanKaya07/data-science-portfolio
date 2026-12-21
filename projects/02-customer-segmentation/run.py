"""Redraw checked saved reports, or explicitly rerun the original analysis."""

from pathlib import Path
import argparse
import os

ROOT = Path(__file__).resolve().parent


def main():
    """Optionally refresh analysis, validate saved results, save a chart and display it."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--refresh", action="store_true", help="Download/cache data and recompute the analysis"
    )
    parser.add_argument("--show", action="store_true", help="Also open the figure window")
    args = parser.parse_args()
    os.chdir(ROOT)
    if args.refresh:
        import analyze

        analyze.download()
        analyze.OUT.mkdir(exist_ok=True)
        analyze.retail()
    import matplotlib

    if not args.show:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import plot_results

    fig, filename, checks = plot_results.segments()
    (ROOT / "results").mkdir(exist_ok=True)
    destination = ROOT / "results" / filename
    fig.savefig(destination, dpi=140)
    print("Validated results:", checks)
    print("Chart:", destination.relative_to(ROOT))
    if args.show:
        plt.show()
    else:
        plt.close(fig)


if __name__ == "__main__":
    main()
