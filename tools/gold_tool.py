"""Gold Tool - Fetches gold prices (international + INR proxy)."""

import yfinance as yf
from config import GOLD_SYMBOL, GOLD_INR_SYMBOL


class GoldTool:
    """Fetches real-time gold price data."""

    def __init__(self):
        self.name = "GoldTool"

    def get_gold_data(self) -> dict:
        """Fetch current gold prices and trends.

        Returns:
            Dict with gold price data (international USD + INR ETF proxy).
        """
        result = {}

        # International gold futures (USD/oz)
        try:
            gold = yf.Ticker(GOLD_SYMBOL)
            gold_hist = gold.history(period="1mo")
            gold_info = gold.info

            current = gold_info.get("regularMarketPrice", 0)
            prev_close = gold_info.get("previousClose", 0)

            month_return = None
            if len(gold_hist) >= 2:
                month_start = gold_hist["Close"].iloc[0]
                month_end = gold_hist["Close"].iloc[-1]
                month_return = round(((month_end - month_start) / month_start) * 100, 2)

            result["international"] = {
                "symbol": GOLD_SYMBOL,
                "current_price_usd_per_oz": round(current, 2) if current else None,
                "previous_close": round(prev_close, 2) if prev_close else None,
                "day_change_pct": round(((current - prev_close) / prev_close) * 100, 2) if current and prev_close else None,
                "month_return_pct": month_return,
                "currency": "USD",
            }
        except Exception as e:
            result["international"] = {"error": str(e)}

        # Indian Gold ETF (INR proxy)
        try:
            gold_inr = yf.Ticker(GOLD_INR_SYMBOL)
            gold_inr_hist = gold_inr.history(period="1mo")
            gold_inr_info = gold_inr.info

            current_inr = gold_inr_info.get("regularMarketPrice") or gold_inr_info.get("currentPrice", 0)
            prev_close_inr = gold_inr_info.get("previousClose", 0)

            month_return_inr = None
            if len(gold_inr_hist) >= 2:
                month_start = gold_inr_hist["Close"].iloc[0]
                month_end = gold_inr_hist["Close"].iloc[-1]
                month_return_inr = round(((month_end - month_start) / month_start) * 100, 2)

            result["india_etf"] = {
                "symbol": GOLD_INR_SYMBOL,
                "name": "Nippon India ETF Gold BeES",
                "current_price_inr": round(current_inr, 2) if current_inr else None,
                "previous_close": round(prev_close_inr, 2) if prev_close_inr else None,
                "day_change_pct": round(((current_inr - prev_close_inr) / prev_close_inr) * 100, 2) if current_inr and prev_close_inr else None,
                "month_return_pct": month_return_inr,
                "currency": "INR",
            }
        except Exception as e:
            result["india_etf"] = {"error": str(e)}

        return result
