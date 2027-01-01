# Dataset Sources and Collection Plan

## Selected universe

| Company / instrument | Yahoo Finance symbol | Role |
|---|---|---|
| Reliance Industries | `RELIANCE.NS` | Company stock |
| Tata Consultancy Services | `TCS.NS` | Company stock |
| HDFC Bank | `HDFCBANK.NS` | Company stock |
| Infosys | `INFY.NS` | Company stock |
| ICICI Bank | `ICICIBANK.NS` | Company stock |
| NIFTY 50 | `^NSEI` | Separate market benchmark |

The five company symbols use Yahoo Finance's NSE suffix convention. NIFTY 50 is downloaded separately and must not be counted as a sixth company.

## Provider and method

- Provider: Yahoo Finance, accessed using the third-party Python package `yfinance`.
- Frequency: Daily historical observations.
- Planned period: 2022-01-01 through the collection date in 2027 (end date passed to Yahoo is exclusive).
- Fields: Date, Stock Symbol, Company, Open, High, Low, Close, Adj Close and Volume.
- The script records the retrieval timestamp and requested date range in `data/raw/download_metadata.json`.

## Important notes

1. `yfinance` is not affiliated with or endorsed by Yahoo. Its documentation describes the package as an interface to Yahoo Finance data; review Yahoo's terms before any use beyond personal research/education.
2. The downloader requests `auto_adjust=False` to retain separate Close and Adj Close fields where supplied.
3. Market holidays and weekends naturally have no daily trading rows.
4. The script does not invent, interpolate or fill missing observations. Raw provider data is saved separately; data quality handling belongs to Day 4.
5. If a ticker returns no data or an unexpected schema, the script reports the failure instead of silently creating a misleading dataset.
6. The benchmark is stored in its own CSV for later comparison.

## References

- yfinance download API and date/interval parameters: https://ranaroussi.github.io/yfinance/reference/api/yfinance.download.html
- yfinance project disclaimer and intended research/educational use: https://github.com/ranaroussi/yfinance
- NSE ticker suffix example for Indian listings: https://aksmtr.com/articles/5-how-to-find-yfinance-ticker-symbols-for-indian-stocks
