# Bluestock Mutual Fund Analytics Report

---

## 1. Project Overview
This project builds an end-to-end mutual fund analytics system that collects NAV data, stores it in a structured database, and performs performance and risk analysis to support investment decisions.

---

## 2. Data Sources
- MF API (https://api.mfapi.in)
- AMFI Fund Master dataset
- NAV historical data for multiple schemes

---

## 3. Data Pipeline (ETL)
- Extracted NAV data using REST API
- Cleaned and standardized date & NAV fields
- Stored data in SQLite database
- Built automated ingestion pipeline

---

## 4. Database Design
Two main tables:
- fund_master (scheme metadata)
- nav_history (daily NAV values)

---

## 5. Exploratory Data Analysis
- Equity funds dominate dataset
- Large-cap funds show stable NAV growth
- NAV trends show long-term upward movement with volatility spikes

---

## 6. Performance Metrics
- CAGR computed for each fund
- Volatility annualized using 252 trading days
- Sharpe Ratio used for risk-adjusted performance
- Value at Risk (VaR) calculated for downside risk

---

## 7. Advanced Analytics
- Fund ranking model based on risk-adjusted returns
- Recommendation engine built using return-to-risk ratio
- Portfolio comparison framework developed

---

## 8. Key Insights
- Higher risk funds do not always yield higher returns
- Certain bluechip funds show consistent Sharpe ratios
- Diversification improves risk-adjusted performance

---

## 9. Conclusion
This project demonstrates a complete financial analytics pipeline from raw data ingestion to investment recommendation system.

---