from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

def load_csv_files():
    files = list(RAW_DIR.glob("*.csv"))
    
    if not files:
        print("No CSV files found in data/raw")
        return []

    dfs = []

    for file in files:
        try:
            df = pd.read_csv(file)
            df["source_file"] = file.name

            print(f"\nLoaded: {file.name}")
            print("Shape:", df.shape)
            print("Columns:", df.columns.tolist())

            dfs.append(df)

        except Exception as e:
            print(f"Error loading {file.name}: {e}")

    return dfs


def run_etl():
    print("\n==============================")
    print(" BLUESTOCK ETL PIPELINE START ")
    print("==============================")

    dfs = load_csv_files()

    print("\nTotal datasets loaded:", len(dfs))
    print("ETL Status: SUCCESS")

if __name__ == "__main__":
    run_etl()