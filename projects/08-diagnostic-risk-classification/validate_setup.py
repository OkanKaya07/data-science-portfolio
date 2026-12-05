"""Check imports and bundled inputs before running the standalone project."""
from pathlib import Path
import importlib.metadata
import sys

def validate_setup():
    """Import the required scientific modules and confirm the project has saved reports."""
    import numpy, pandas, scipy, matplotlib, sklearn, openpyxl
    root = Path(__file__).resolve().parent
    assert (root / 'reports').is_dir(), 'Missing bundled reports'
    print('Python:', sys.executable)
    for package in ['numpy', 'pandas', 'scipy', 'matplotlib', 'scikit-learn', 'openpyxl']:
        print(package, importlib.metadata.version(package))
    print('PASS: scientific imports and project inputs')

if __name__ == '__main__':
    validate_setup()
