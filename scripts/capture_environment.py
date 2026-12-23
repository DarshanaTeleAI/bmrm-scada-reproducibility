"""Record the current environment without importing or fitting any model."""
import argparse
import importlib.metadata
import json
import platform
import sys
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", default="results/environment.json")
args = parser.parse_args()
packages = ["numpy", "pandas", "scipy", "scikit-learn", "ctgan", "torch", "imbalanced-learn", "sdv", "joblib", "threadpoolctl", "psutil", "matplotlib", "seaborn"]
versions = {}
for package in packages:
    try:
        versions[package] = importlib.metadata.version(package)
    except importlib.metadata.PackageNotFoundError:
        versions[package] = None
record = {"python": platform.python_version(), "platform": platform.platform(), "executable": sys.executable, "packages": versions}
path = Path(args.output)
path.parent.mkdir(parents=True, exist_ok=True)
path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
print(path.resolve())
