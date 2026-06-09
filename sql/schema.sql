-- =========================
-- FUND MASTER TABLE
-- =========================
CREATE TABLE IF NOT EXISTS fund_master (
    amfi_code TEXT PRIMARY KEY,
    fund_house TEXT,
    scheme_name TEXT,
    category TEXT,
    sub_category TEXT,
    plan TEXT,
    launch_date TEXT,
    benchmark TEXT,
    expense_ratio_pct REAL,
    exit_load_pct REAL,
    min_sip_amount REAL,
    min_lumpsum_amount REAL,
    fund_manager TEXT,
    risk_category TEXT,
    sebi_category_code TEXT
);

-- =========================
-- NAV HISTORY TABLE
-- =========================
CREATE TABLE IF NOT EXISTS nav_history (
    scheme_code TEXT,
    nav_date TEXT,
    nav REAL
);
