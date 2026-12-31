# Stock Market Data Analysis

An industry-oriented data analytics project to explore historical stock market prices, trading volume, returns, trends and volatility using Python, PostgreSQL and Power BI.

> **Project status:** Day 1 of 15 — project definition and repository setup. Dataset collection and analysis have not started.

## Problem Statement

Raw historical stock market data does not directly explain price behaviour, trading activity, performance or volatility. This project will establish a reproducible workflow to collect, validate, analyse and visualise historical market data, turning it into clear analytical findings for financial and business reporting.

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

## Planned Technology Stack

Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook, PostgreSQL, Power BI/DAX, CSV/Excel, Git and GitHub.

## Project Architecture

1. **Data sources:** Yahoo Finance (via yfinance), Kaggle, or Alpha Vantage where appropriate.
2. **Raw storage:** Original downloaded CSV files in `data/raw/`.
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
├── src/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Data and Reproducibility

No stock prices, returns or findings are fabricated. Dataset providers, symbols, date coverage, retrieval date and any adjustments will be documented when data collection begins. Raw source data will be kept separate from cleaned data. API credentials, if needed, must be stored in local environment variables and never committed.

## How to Run

Setup and execution instructions will be added as the Python, PostgreSQL and Power BI components are implemented. See `.env.example` for the planned environment-variable convention.

## Limitations and Responsible Use

This project is for historical data analysis and education. Market data may contain gaps, corporate-action adjustments, differing trading calendars or provider-specific limitations. Historical performance does not guarantee future results. The project does not provide buy/sell recommendations or investment advice.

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
- [ ] Day 2–15: Pending.

---
**Maintainer:** [vaibhav2307-gif](https://github.com/vaibhav2307-gif)
