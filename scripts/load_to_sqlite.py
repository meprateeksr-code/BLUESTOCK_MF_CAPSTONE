from pathlib import Path
import pandas as pd
import sqlite3


BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "data" / "db" / "bluestock_mf.db"


fund_master = pd.read_csv(BASE_DIR / "data/raw/01_fund_master.csv")


nav_files = list((BASE_DIR / "data/raw").glob("*NAV.csv"))

nav_history = pd.concat(
    [pd.read_csv(f) for f in nav_files],
    ignore_index=True
)

conn = sqlite3.connect(DB_PATH)


fund_master.to_sql("fund_master", conn, if_exists="replace", index=False)
nav_history.to_sql("nav_history", conn, if_exists="replace", index=False)


print("\nDATABASE CREATED SUCCESSFULLY")
print("Fund Master rows:", len(fund_master))
print("NAV History rows:", len(nav_history))

conn.close()