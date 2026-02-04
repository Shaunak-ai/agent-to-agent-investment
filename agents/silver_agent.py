"""Silver Agent - Specialist agent for silver investments."""

from agents.base_agent import BaseAgent
from tools.silver_tool import SilverTool


class SilverAgent(BaseAgent):
    """Agent that fetches and summarizes silver price data."""

    def __init__(self):
        super().__init__("SilverAgent")
        self.tool = SilverTool()

    def fetch_data(self, **kwargs) -> dict:
        return self.tool.get_silver_data()

    def summarize(self, data: dict) -> str:
        lines = ["=== Silver Market Data ===\n"]

        intl = data.get("international", {})
        if "error" in intl:
            lines.append(f"  International: Error - {intl['error']}")
        else:
            lines.append(
                f"  International Silver Futures ({intl.get('symbol', 'SI=F')}):\n"
                f"    Price: ${intl.get('current_price_usd_per_oz', 'N/A')}/oz\n"
                f"    Day Change: {intl.get('day_change_pct', 'N/A')}%\n"
                f"    Month Return: {intl.get('month_return_pct', 'N/A')}%"
            )

        india = data.get("india_etf", {})
        if "error" in india:
            lines.append(f"  India ETF: Error - {india['error']}")
        else:
            lines.append(
                f"\n  India Silver ETF ({india.get('symbol', 'SILVERBEES.NS')}):\n"
                f"    Price: INR {india.get('current_price_inr', 'N/A')}\n"
                f"    Day Change: {india.get('day_change_pct', 'N/A')}%\n"
                f"    Month Return: {india.get('month_return_pct', 'N/A')}%"
            )

        return "\n".join(lines)
