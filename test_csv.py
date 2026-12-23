import pandas as pd
from pathlib import Path

project_dir = Path(__file__).resolve().parent
csv_files = {
    "dis_sym_dataset_comb.csv": project_dir
    / "data_files"
    / "processed_data"
    / "dis_sym_dataset_comb.csv",
    "dis_sym_dataset_norm.csv": project_dir
    / "data_files"
    / "processed_data"
    / "dis_sym_dataset_norm.csv",
}

for name, path in csv_files.items():
    if not path.is_file():
        raise FileNotFoundError(f"Required dataset not found: {path}")

    df = pd.read_csv(path)
    print(f"Found {name}")
    print(f"  Shape: {df.shape}")
    print(f"  First columns: {df.columns[:5].tolist()}")
