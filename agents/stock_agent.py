"""Stock Agent - Specialist agent for BSE/NSE equities."""

from agents.base_agent import BaseAgent
from tools.stock_tool import StockTool
from config import SECTOR_STOCKS


class StockAgent(BaseAgent):
    """Agent that fetches and summarizes BSE/NSE stock data."""

    def __init__(self):
        super().__init__("StockAgent")
        self.tool = StockTool()

    def fetch_data(self, sectors: list[str] | None = None, **kwargs) -> dict:
        """Fetch stock data for requested sectors.

        Args:
            sectors: List of sector names to query. If None, uses all sectors.
        """
        return self.tool.get_sector_stocks(SECTOR_STOCKS, sectors=sectors)

    def summarize(self, data: dict) -> str:
        lines = ["=== BSE/NSE Stock Market Data ===\n"]
        for sector, stocks in data.items():
            lines.append(f"\n--- {sector.upper()} ---")
            for s in stocks:
                if "error" in s:
                    lines.append(f"  {s['ticker']}: Error - {s['error']}")
                    continue
                price = s.get("current_price_inr", "N/A")
                day = s.get("day_change_pct", "N/A")
                month = s.get("month_return_pct", "N/A")
                pe = s.get("pe_ratio", "N/A")
                lines.append(
                    f"  {s['name']} ({s['ticker']}): "
                    f"INR {price} | Day: {day}% | Month: {month}% | PE: {pe}"
                )
        return "\n".join(lines)
