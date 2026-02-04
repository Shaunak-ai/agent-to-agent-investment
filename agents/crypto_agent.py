"""Crypto Agent - Specialist agent for cryptocurrency investments."""

from agents.base_agent import BaseAgent
from tools.crypto_tool import CryptoTool


class CryptoAgent(BaseAgent):
    """Agent that fetches and summarizes cryptocurrency data."""

    def __init__(self):
        super().__init__("CryptoAgent")
        self.tool = CryptoTool()

    def fetch_data(self, **kwargs) -> dict:
        data = self.tool.get_crypto_data()
        return {"coins": data}

    def summarize(self, data: dict) -> str:
        lines = ["=== Cryptocurrency Market Data ===\n"]
        coins = data.get("coins", [])

        for coin in coins:
            if "error" in coin:
                lines.append(f"  Error: {coin['error']}")
                continue
            lines.append(
                f"  {coin['name']} ({coin['symbol']}):\n"
                f"    Price: INR {coin.get('current_price_inr', 'N/A'):,}\n"
                f"    Day: {coin.get('day_change_pct', 'N/A')}% | "
                f"Week: {coin.get('week_change_pct', 'N/A')}% | "
                f"Month: {coin.get('month_change_pct', 'N/A')}%\n"
                f"    Market Cap: INR {coin.get('market_cap_inr', 0):,}\n"
            )

        return "\n".join(lines)
