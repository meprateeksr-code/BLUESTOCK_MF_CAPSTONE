from pathlib import Path
import requests
import pandas as pd
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

def fetch_nav(code, name):
    url = f"https://api.mfapi.in/mf/{code}"
    res = requests.get(url, timeout=10).json()

    df = pd.DataFrame(res["data"])
    df["scheme_code"] = code
    df["scheme_name"] = name

    return df

def run():
    schemes = {
        "HDFC_Top100": 125497,
        "SBI_Bluechip": 119551,
        "ICICI_Bluechip": 120503,
        "Nippon_LargeCap": 118632,
        "Axis_Bluechip": 119092,
        "Kotak_Bluechip": 120841
    }

    all_data = []

    for name, code in schemes.items():
        df = fetch_nav(code, name)
        all_data.append(df)

    final_df = pd.concat(all_data, ignore_index=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    output_file = RAW_DIR / f"nav_snapshot_{timestamp}.csv"

    final_df.to_csv(output_file, index=False)

    print(f"Saved NAV snapshot: {output_file}")

if __name__ == "__main__":
    run()