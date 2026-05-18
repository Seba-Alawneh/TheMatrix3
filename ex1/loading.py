import importlib
import sys


def check_packages() -> None:
    packages = ["pandas", "numpy", "matplotlib"]
    print("\nChecking dependencies...")
    notFound = 0
    for pkg in packages:
        try:
            lib = importlib.import_module(pkg)
            print(f"[OK] {pkg} version: ", end="")
            print(f"{getattr(lib, '__version__', 'unknown')}")
        except ImportError:
            print(f"[ERROR] {pkg} is missing!")
            notFound = 1
    if notFound:
        sys.exit(1)


def simulator() -> None:
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    print("Analyzing Matrix data...")
    print("Processing 1000 data points...")
    

if __name__ == "__main__":
    check_packages()
    simulator()
