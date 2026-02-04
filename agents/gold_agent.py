"""Gold Agent - Specialist agent for gold investments."""

from agents.base_agent import BaseAgent
from tools.gold_tool import GoldTool


class GoldAgent(BaseAgent):
    """Agent that fetches and summarizes gold price data."""

    def __init__(self):
        super().__init__("GoldAgent")
        self.tool = GoldTool()

    def fetch_data(self, **kwargs) -> dict:
        return self.tool.get_gold_data()

    def summarize(self, data: dict) -> str:
        lines = ["=== Gold Market Data ===\n"]

        intl = data.get("international", {})
        if "error" in intl:
            lines.append(f"  International: Error - {intl['error']}")
        else:
            lines.append(
                f"  International Gold Futures ({intl.get('symbol', 'GC=F')}):\n"
                f"    Price: ${intl.get('current_price_usd_per_oz', 'N/A')}/oz\n"
                f"    Day Change: {intl.get('day_change_pct', 'N/A')}%\n"
                f"    Month Return: {intl.get('month_return_pct', 'N/A')}%"
            )

        india = data.get("india_etf", {})
        if "error" in india:
            lines.append(f"  India ETF: Error - {india['error']}")
        else:
            lines.append(
                f"\n  India Gold ETF ({india.get('symbol', 'GOLDBEES.NS')}):\n"
                f"    Price: INR {india.get('current_price_inr', 'N/A')}\n"
                f"    Day Change: {india.get('day_change_pct', 'N/A')}%\n"
                f"    Month Return: {india.get('month_return_pct', 'N/A')}%"
            )

        return "\n".join(lines)
