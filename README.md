# Stock Market Data Analysis

An industry-oriented data analytics project to explore historical stock market prices, trading volume, returns, trends and volatility using Python, PostgreSQL and Power BI.

> **Project status:** Day 2 of 15 — dataset downloader and source documentation committed. Raw CSV generation must be run locally and verified before Day 3.

## Problem Statement

Raw historical stock market data does not directly explain price behaviour, trading activity, performance or volatility. This project establishes a reproducible workflow to collect, validate, analyse and visualise historical market data, turning it into clear analytical findings for financial and business reporting.

## Objectives

- Study historical data for at least five publicly traded companies.
- Examine price movements, trading volume and market trends.
- Calculate daily/monthly returns, moving averages, volatility and drawdowns.
- Use PostgreSQL for structured querying, aggregation and window-function analysis.
- Use Python (Pandas, NumPy, Matplotlib and Seaborn) for cleaning, EDA and metrics.
- Build an interactive Power BI dashboard with documented KPIs.
- Communicate evidence-based findings, limitations and recommendations.

## Business Questions

1. What are the highest, lowest and average closing prices for each stock?
2. Which stock has the highest total and average trading volume?
3. How did each stock perform over the selected historical period?
4. Which stock experienced the highest historical volatility?
5. What monthly and yearly price patterns are visible?
6. How do daily returns compare across the selected companies?
7. Is trading volume associated with unusually large price movements?
8. What were the largest historical drawdowns?
9. How did selected stocks compare with a suitable benchmark?
10. What insights can be supported by the analysis?

## Technology Stack

Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook, PostgreSQL, Power BI/DAX, CSV/Excel, Git and GitHub.

## Project Architecture

1. **Data source:** Yahoo Finance accessed through the third-party `yfinance` Python package.
2. **Raw storage:** Provider observations in `data/raw/`.
3. **Preparation:** Validation and cleaning with Python; cleaned outputs in `data/processed/`.
4. **Analysis:** Python notebooks and PostgreSQL queries.
5. **Visualisation:** Power BI data model, DAX measures and interactive dashboard.
6. **Communication:** Business insights and recommendations in `reports/`.

## Repository Structure

```text
Stock_market_data_analysis/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── sql/
├── powerbi/
│   └── dashboard_screenshots/
├── reports/
│   ├── dataset_sources.md
│   ├── business_insights.md
│   └── recommendations.md
├── src/
│   └── data_collection.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Day 2: Dataset Collection

Selected NSE-listed companies:

| Company | Yahoo Finance symbol |
|---|---|
| Reliance Industries | `RELIANCE.NS` |
| Tata Consultancy Services | `TCS.NS` |
| HDFC Bank | `HDFCBANK.NS` |
| Infosys | `INFY.NS` |
| ICICI Bank | `ICICIBANK.NS` |

The NIFTY 50 index (`^NSEI`) is collected separately as a benchmark, not as a sixth company. The downloader requests daily data from 2022-01-01 through the collection date. Yahoo's end-date parameter is exclusive.

### Run the downloader

From the repository root:

```bash
python -m pip install -r requirements.txt
python src/data_collection.py
```

Expected raw outputs (created after a successful local run):

- `data/raw/stock_market_ohlcv_raw.csv` — combined five-company dataset.
- `data/raw/RELIANCE_NS_raw.csv`, `TCS_NS_raw.csv`, `HDFCBANK_NS_raw.csv`, `INFY_NS_raw.csv`, `ICICIBANK_NS_raw.csv` — individual stock files.
- `data/raw/nifty50_benchmark_raw.csv` — separate benchmark file.
- `data/raw/download_metadata.json` — source, retrieval timestamp, date range and row count.

Fields include Date, Stock Symbol, Company, Open, High, Low, Close, Adj Close and Volume. The script preserves raw observations and does not fill missing values or fabricate prices. See [dataset source notes](reports/dataset_sources.md).

**Important:** `yfinance` is an unofficial third-party interface to Yahoo Finance, not endorsed by Yahoo. Review provider terms and use the data only within permitted terms. This project is for educational/personal analysis, not commercial redistribution.

## Data and Reproducibility

Dataset provider, symbols, date coverage, retrieval timestamp and any adjustments are documented. Raw source data is kept separate from cleaned data. API credentials, if needed, must be stored in local environment variables and never committed.

## Limitations and Responsible Use

Market data may contain gaps, corporate-action adjustments, differing trading calendars or provider-specific limitations. Historical performance does not guarantee future results. This project does not provide buy/sell recommendations or investment advice.

## 15-Day Roadmap

| Day | Focus |
|---:|---|
| 1 | Project setup and problem statement |
| 2 | Dataset collection |
| 3 | Data understanding and exploration |
| 4 | Data cleaning |
| 5 | PostgreSQL setup |
| 6 | Basic SQL analysis |
| 7 | Advanced SQL analysis |
| 8 | Python analysis |
| 9 | Exploratory data analysis |
| 10 | Advanced financial metrics |
| 11 | Power BI data preparation |
| 12 | Interactive Power BI dashboard |
| 13 | Business insights |
| 14 | Recommendations and documentation |
| 15 | Final review and GitHub publishing |

## Project Progress

- [x] Day 1: Define project scope, questions, architecture and repository structure.
- [x] Day 2: Select stock universe, document data source and commit reproducible downloader.
- [ ] Day 2 validation: Run downloader locally and verify raw CSV files.
- [ ] Day 3–15: Pending.

---
**Maintainer:** [vaibhav2307-gif](https://github.com/vaibhav2307-gif)
