"""Stock Tool - Fetches BSE/NSE stock prices and metrics using yfinance."""

import yfinance as yf
from typing import Optional


class StockTool:
    """Fetches real-time stock data for BSE/NSE listed companies."""

    def __init__(self):
        self.name = "StockTool"

    def get_stock_data(self, tickers: list[str]) -> list[dict]:
        """Fetch current price and key metrics for a list of stock tickers.

        Args:
            tickers: List of stock ticker symbols (e.g., ["TCS.NS", "INFY.NS"])

        Returns:
            List of dicts with stock data for each ticker.
        """
        results = []
        for ticker_symbol in tickers:
            try:
                ticker = yf.Ticker(ticker_symbol)
                info = ticker.info
                hist = ticker.history(period="1mo")

                current_price = info.get("currentPrice") or info.get("regularMarketPrice", 0)
                prev_close = info.get("previousClose", 0)

                # Calculate 1-month return from history
                month_return = None
                if len(hist) >= 2:
                    month_start = hist["Close"].iloc[0]
                    month_end = hist["Close"].iloc[-1]
                    month_return = round(((month_end - month_start) / month_start) * 100, 2)

                results.append({
                    "ticker": ticker_symbol,
                    "name": info.get("shortName", ticker_symbol),
                    "current_price_inr": round(current_price, 2) if current_price else None,
                    "previous_close": round(prev_close, 2) if prev_close else None,
                    "day_change_pct": round(((current_price - prev_close) / prev_close) * 100, 2) if current_price and prev_close else None,
                    "month_return_pct": month_return,
                    "52_week_high": info.get("fiftyTwoWeekHigh"),
                    "52_week_low": info.get("fiftyTwoWeekLow"),
                    "pe_ratio": info.get("trailingPE"),
                    "market_cap": info.get("marketCap"),
                    "sector": info.get("sector", "N/A"),
                    "currency": info.get("currency", "INR"),
                })
            except Exception as e:
                results.append({
                    "ticker": ticker_symbol,
                    "error": str(e),
                })

        return results

    def get_sector_stocks(self, sector_tickers: dict[str, list[str]], sectors: Optional[list[str]] = None) -> dict[str, list[dict]]:
        """Fetch stock data grouped by sector.

        Args:
            sector_tickers: Dict mapping sector names to ticker lists.
            sectors: Optional filter for specific sectors. If None, fetches all.

        Returns:
            Dict mapping sector names to lists of stock data.
        """
        result = {}
        for sector, tickers in sector_tickers.items():
            if sectors and sector not in sectors:
                continue
            result[sector] = self.get_stock_data(tickers)
        return result
