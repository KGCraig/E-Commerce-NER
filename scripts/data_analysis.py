import json
from pathlib import Path
from collections import Counter
import seaborn as sb
import pandas as pd

def main():

    # Handling Paths
    base_path = Path.cwd()
    root = base_path.parent

    data_path = root / "data" / "labeled"
    file_path = data_path / "amazon_products_labeled.json"
    output_path = root / "output" / "plots"

    output_path.mkdir(
        parents=True, exist_ok=True
    )  # Creates the output folder if it doesn't already exist

if __name__ == '__main__':
    main()