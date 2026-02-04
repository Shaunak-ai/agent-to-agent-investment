"""Silver Tool - Fetches silver prices (international + INR proxy)."""

import yfinance as yf
from config import SILVER_SYMBOL, SILVER_INR_SYMBOL


class SilverTool:
    """Fetches real-time silver price data."""

    def __init__(self):
        self.name = "SilverTool"

    def get_silver_data(self) -> dict:
        """Fetch current silver prices and trends.

        Returns:
            Dict with silver price data (international USD + INR ETF proxy).
        """
        result = {}

        # International silver futures (USD/oz)
        try:
            silver = yf.Ticker(SILVER_SYMBOL)
            silver_hist = silver.history(period="1mo")
            silver_info = silver.info

            current = silver_info.get("regularMarketPrice", 0)
            prev_close = silver_info.get("previousClose", 0)

            month_return = None
            if len(silver_hist) >= 2:
                month_start = silver_hist["Close"].iloc[0]
                month_end = silver_hist["Close"].iloc[-1]
                month_return = round(((month_end - month_start) / month_start) * 100, 2)

            result["international"] = {
                "symbol": SILVER_SYMBOL,
                "current_price_usd_per_oz": round(current, 2) if current else None,
                "previous_close": round(prev_close, 2) if prev_close else None,
                "day_change_pct": round(((current - prev_close) / prev_close) * 100, 2) if current and prev_close else None,
                "month_return_pct": month_return,
                "currency": "USD",
            }
        except Exception as e:
            result["international"] = {"error": str(e)}

        # Indian Silver ETF (INR proxy)
        try:
            silver_inr = yf.Ticker(SILVER_INR_SYMBOL)
            silver_inr_hist = silver_inr.history(period="1mo")
            silver_inr_info = silver_inr.info

            current_inr = silver_inr_info.get("regularMarketPrice") or silver_inr_info.get("currentPrice", 0)
            prev_close_inr = silver_inr_info.get("previousClose", 0)

            month_return_inr = None
            if len(silver_inr_hist) >= 2:
                month_start = silver_inr_hist["Close"].iloc[0]
                month_end = silver_inr_hist["Close"].iloc[-1]
                month_return_inr = round(((month_end - month_start) / month_start) * 100, 2)

            result["india_etf"] = {
                "symbol": SILVER_INR_SYMBOL,
                "name": "Nippon India Silver ETF",
                "current_price_inr": round(current_inr, 2) if current_inr else None,
                "previous_close": round(prev_close_inr, 2) if prev_close_inr else None,
                "day_change_pct": round(((current_inr - prev_close_inr) / prev_close_inr) * 100, 2) if current_inr and prev_close_inr else None,
                "month_return_pct": month_return_inr,
                "currency": "INR",
            }
        except Exception as e:
            result["india_etf"] = {"error": str(e)}

        return result
