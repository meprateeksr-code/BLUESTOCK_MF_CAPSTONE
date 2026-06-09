import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
from pathlib import Path


st.set_page_config(page_title="Mutual Fund Analytics", layout="wide")

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "data" / "db" / "bluestock_mf.db"


@st.cache_data
def load_data():
    conn = sqlite3.connect(DB_PATH)

    nav = pd.read_sql("SELECT * FROM nav_history", conn)
    fund = pd.read_sql("SELECT * FROM fund_master", conn)

    conn.close()
    return nav, fund

nav, fund = load_data()


nav["date"] = pd.to_datetime(nav["date"], errors="coerce", format="%d-%m-%Y")
nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")

nav = nav.dropna()


st.sidebar.title("Filters")

scheme_list = nav["scheme_code"].unique()
selected_scheme = st.sidebar.selectbox("Select Scheme", scheme_list)

fund_house_list = fund["fund_house"].dropna().unique()
selected_fund_house = st.sidebar.selectbox("Select Fund House", fund_house_list)


filtered_nav = nav[nav["scheme_code"] == selected_scheme]

merged = filtered_nav.merge(
    fund,
    left_on="scheme_code",
    right_on="amfi_code",
    how="left"
)

st.title("📊 Mutual Fund Analytics Dashboard")


col1, col2, col3 = st.columns(3)

col1.metric("Total NAV Records", len(filtered_nav))
col2.metric("Latest NAV", round(filtered_nav["nav"].iloc[-1], 2))
col3.metric("Fund House", merged["fund_house"].iloc[0])


st.subheader("📈 NAV Trend")

fig = px.line(
    filtered_nav,
    x="date",
    y="nav",
    title="NAV Over Time"
)

st.plotly_chart(fig, use_container_width=True)


st.subheader("⚖ Risk Insights")

filtered_nav["return"] = filtered_nav["nav"].pct_change()

volatility = filtered_nav["return"].std() * (252 ** 0.5)

st.metric("Volatility (Annualized)", round(volatility, 4))


st.subheader("📄 Raw Data")

st.dataframe(filtered_nav.tail(20))