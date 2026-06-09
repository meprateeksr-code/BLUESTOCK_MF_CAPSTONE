from pathlib import Path
import pandas as pd
import numpy as np
import sqlite3


BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "db" / "bluestock_mf.db"


def load_data():
    conn = sqlite3.connect(DB_PATH)
    nav = pd.read_sql("SELECT * FROM nav_history", conn)
    conn.close()
    return nav


def clean_data(nav):
    nav["date"] = pd.to_datetime(
        nav["date"],
        format="%d-%m-%Y",
        errors="coerce"
    )

    nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")

    nav = nav.dropna(subset=["date", "nav"])
    nav = nav.sort_values(["scheme_code", "date"])

    return nav


def compute_returns(nav):
    nav["return"] = nav.groupby("scheme_code")["nav"].pct_change()
    return nav


def compute_var(returns, confidence=0.05):
    return np.percentile(returns.dropna(), confidence * 100)


def compute_metrics(nav):
    results = []

    for scheme, df in nav.groupby("scheme_code"):
        returns = df["return"].dropna()

        if len(returns) < 10:
            continue

        var_95 = compute_var(returns)
        volatility = returns.std() * np.sqrt(252)
        mean_return = returns.mean() * 252

        results.append({
            "scheme_code": scheme,
            "annual_return": mean_return,
            "volatility": volatility,
            "VaR_95": var_95
        })

    return pd.DataFrame(results)


def score_funds(df):
    # Higher return + lower risk = better score
    df["score"] = (
        (df["annual_return"] / (df["volatility"] + 1e-6))
        - abs(df["VaR_95"])
    )

    return df.sort_values("score", ascending=False)


def run():
    print("\n=== ADVANCED ANALYTICS PIPELINE STARTED ===")

    nav = load_data()
    nav = clean_data(nav)
    nav = compute_returns(nav)

    metrics = compute_metrics(nav)
    ranked = score_funds(metrics)

    print("\nTop 5 Recommended Funds:\n")
    print(ranked.head(5))

    output_path = BASE_DIR / "data" / "processed" / "fund_ranking.csv"
    ranked.to_csv(output_path, index=False)

    print(f"\nSaved results to: {output_path}")
    print("\n=== PIPELINE COMPLETED SUCCESSFULLY ===")


if __name__ == "__main__":
    run()