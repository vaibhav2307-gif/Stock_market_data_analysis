"""
Download five years of daily NSE OHLCV data from Yahoo Finance via yfinance.

Run from the repository root:
    python src/data_collection.py

This script writes untouched provider output (plus Date and Stock Symbol identifiers)
to data/raw/. It does not clean, fill, interpolate, or fabricate market observations.
"""
from __future__ import annotations

import json
import logging
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pandas as pd
import yfinance as yf

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
START_DATE = "2022-01-01"
# Yahoo Finance treats end as exclusive. Include today's date in the request window.
END_DATE = (date.today() + timedelta(days=1)).isoformat()

STOCKS = {
    "RELIANCE.NS": "Reliance Industries",
    "TCS.NS": "Tata Consultancy Services",
    "HDFCBANK.NS": "HDFC Bank",
    "INFY.NS": "Infosys",
    "ICICIBANK.NS": "ICICI Bank",
}
BENCHMARK = "^NSEI"  # NIFTY 50; saved separately, not counted as a company.

REQUIRED_COLUMNS = ["Open", "High", "Low", "Close", "Adj Close", "Volume"]


def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)],
    )


def download_one(symbol: str, company_name: str) -> pd.DataFrame:
    """Fetch daily OHLCV history for one Yahoo Finance symbol."""
    logging.info("Downloading %s (%s)", company_name, symbol)
    ticker = yf.Ticker(symbol)
    frame = ticker.history(
        start=START_DATE,
        end=END_DATE,
        interval="1d",
        auto_adjust=False,
        actions=False,
    )

    if frame.empty:
        raise RuntimeError(
            f"No data returned for {symbol}. Check the symbol, internet connection, "
            "Yahoo Finance availability, and try again later."
        )

    missing = [column for column in REQUIRED_COLUMNS if column not in frame.columns]
    if missing:
        raise RuntimeError(f"{symbol}: provider response is missing columns: {missing}")

    frame = frame.reset_index()
    date_column = "Date" if "Date" in frame.columns else "Datetime"
    if date_column not in frame.columns:
        raise RuntimeError(f"{symbol}: no Date/Datetime field in provider response")

    output = frame.rename(columns={date_column: "Date"}).copy()
    output["Date"] = pd.to_datetime(output["Date"], errors="coerce").dt.date
    output.insert(1, "Stock Symbol", symbol)
    output.insert(2, "Company", company_name)
    output = output[["Date", "Stock Symbol", "Company"] + REQUIRED_COLUMNS]

    if output["Date"].isna().any():
        raise RuntimeError(f"{symbol}: invalid dates found in provider response")
    if output.duplicated(subset=["Date", "Stock Symbol"]).any():
        raise RuntimeError(f"{symbol}: duplicate trading dates found in provider response")

    # Do not silently fill missing prices or volumes. Preserve provider values as received.
    for column in REQUIRED_COLUMNS:
        output[column] = pd.to_numeric(output[column], errors="coerce")

    output_path = RAW_DIR / f"{symbol.replace('^', '').replace('.', '_')}_raw.csv"
    output.to_csv(output_path, index=False, date_format="%Y-%m-%d")
    logging.info("Saved %s rows to %s", len(output), output_path.relative_to(ROOT))
    return output


def main() -> int:
    configure_logging()
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    stock_frames = []
    failures = []
    for symbol, company in STOCKS.items():
        try:
            stock_frames.append(download_one(symbol, company))
        except Exception as exc:  # Keep attempting other symbols; report failures at end.
            logging.exception("Failed to download %s", symbol)
            failures.append({"symbol": symbol, "error": str(exc)})

    if failures:
        logging.error("Some stock downloads failed. No combined file will be written.")
        logging.error("Failures: %s", json.dumps(failures, indent=2))
        return 1

    combined = pd.concat(stock_frames, ignore_index=True)
    combined = combined.sort_values(["Stock Symbol", "Date"]).reset_index(drop=True)
    combined_path = RAW_DIR / "stock_market_ohlcv_raw.csv"
    combined.to_csv(combined_path, index=False, date_format="%Y-%m-%d")
    logging.info("Saved combined stock dataset: %s rows", len(combined))

    # Download the market benchmark separately so it is not mixed into the five-stock universe.
    try:
        benchmark = download_one(BENCHMARK, "NIFTY 50 Benchmark")
        benchmark_path = RAW_DIR / "nifty50_benchmark_raw.csv"
        benchmark.to_csv(benchmark_path, index=False, date_format="%Y-%m-%d")
        logging.info("Saved benchmark: %s rows", len(benchmark))
    except Exception:
        logging.exception("Benchmark download failed; stock dataset was still saved.")
        failures.append({"symbol": BENCHMARK, "error": "Benchmark download failed; see log."})

    metadata = {
        "source": "Yahoo Finance via yfinance (unofficial third-party library)",
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "start_date_inclusive": START_DATE,
        "end_date_exclusive": END_DATE,
        "interval": "1d",
        "stock_symbols": list(STOCKS.keys()),
        "benchmark_symbol": BENCHMARK,
        "stock_rows": int(len(combined)),
        "stock_file": combined_path.name,
        "benchmark_download_failed": any(item["symbol"] == BENCHMARK for item in failures),
        "note": "Raw provider observations; no imputation, cleaning, or fabricated values.",
    }
    metadata_path = RAW_DIR / "download_metadata.json"
    metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    logging.info("Wrote download metadata to %s", metadata_path.relative_to(ROOT))

    if failures:
        logging.warning("Completed with benchmark warning(s): %s", failures)
    logging.info("Dataset collection finished.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
