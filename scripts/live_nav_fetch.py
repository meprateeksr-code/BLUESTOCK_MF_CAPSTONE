from pathlib import Path
import pandas as pd
import requests

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

def fetch_nav(scheme_code, name):
    url = f"https://api.mfapi.in/mf/{scheme_code}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        df = pd.DataFrame(data["data"])
        df["scheme_code"] = scheme_code
        df["scheme_name"] = name

        file_path = RAW_DIR / f"{name}_NAV.csv"
        df.to_csv(file_path, index=False)

        print(f"Saved: {file_path} | Rows: {len(df)}")

        return df

    except Exception as e:
        print(f"Failed for {name}: {e}")
        return None


def run():
    schemes = {
        "HDFC_Top100": 125497,
        "SBI_Bluechip": 119551,
        "ICICI_Bluechip": 120503,
        "Nippon_LargeCap": 118632,
        "Axis_Bluechip": 119092,
        "Kotak_Bluechip": 120841
    }

    all_dfs = []

    print("\n===== FETCHING LIVE NAV DATA =====\n")

    for name, code in schemes.items():
        df = fetch_nav(code, name)
        if df is not None:
            all_dfs.append(df)

    print("\nTotal funds fetched:", len(all_dfs))


if __name__ == "__main__":
    run()