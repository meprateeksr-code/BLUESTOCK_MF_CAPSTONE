from pathlib import Path
import pandas as pd
import sqlite3

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "data" / "db" / "bluestock_mf.db"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "dashboard_data.csv"

def load_data():
    conn = sqlite3.connect(DB_PATH)

    nav = pd.read_sql("SELECT * FROM nav_history", conn)
    fund = pd.read_sql("SELECT * FROM fund_master", conn)

    conn.close()
    return nav, fund


def clean_nav(nav):
    nav["date"] = pd.to_datetime(
        nav["date"],
        format="%d-%m-%Y",
        errors="coerce"
    )

    nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")

    nav = nav.dropna()
    nav = nav.sort_values(["scheme_code", "date"])

    return nav


def build_dashboard_dataset(nav, fund):
    df = nav.merge(
        fund[[
            "amfi_code",
            "fund_house",
            "category",
            "risk_category"
        ]],
        left_on="scheme_code",
        right_on="amfi_code",
        how="left"
    )

    df.drop(columns=["amfi_code"], inplace=True)

    return df


def save(df):
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"\nDashboard dataset saved at: {OUTPUT_PATH}")
    print("Shape:", df.shape)


def run():
    print("\n=== BUILDING DASHBOARD DATASET ===")

    nav, fund = load_data()
    nav = clean_nav(nav)
    df = build_dashboard_dataset(nav, fund)

    save(df)

    print("\nDONE ✔ Dashboard dataset ready for Power BI")


if __name__ == "__main__":
    run()