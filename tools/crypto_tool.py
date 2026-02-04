"""Crypto Tool - Fetches cryptocurrency prices from CoinGecko free API."""

import requests
from config import CRYPTO_TICKERS


class CryptoTool:
    """Fetches real-time cryptocurrency data from CoinGecko."""

    COINGECKO_API = "https://api.coingecko.com/api/v3"

    def __init__(self):
        self.name = "CryptoTool"

    def get_crypto_data(self, coin_ids: list[str] | None = None) -> list[dict]:
        """Fetch current crypto prices and market data.

        Args:
            coin_ids: List of CoinGecko coin IDs. Defaults to CRYPTO_TICKERS from config.

        Returns:
            List of dicts with crypto market data.
        """
        if coin_ids is None:
            coin_ids = CRYPTO_TICKERS

        ids_str = ",".join(coin_ids)
        url = (
            f"{self.COINGECKO_API}/coins/markets"
            f"?vs_currency=inr&ids={ids_str}"
            f"&order=market_cap_desc&per_page=50&page=1"
            f"&sparkline=false&price_change_percentage=24h,7d,30d"
        )

        try:
            response = requests.get(url, timeout=15)
            response.raise_for_status()
            data = response.json()
        except Exception as e:
            return [{"error": f"Failed to fetch crypto data: {e}"}]

        results = []
        for coin in data:
            results.append({
                "id": coin.get("id"),
                "symbol": coin.get("symbol", "").upper(),
                "name": coin.get("name"),
                "current_price_inr": coin.get("current_price"),
                "market_cap_inr": coin.get("market_cap"),
                "total_volume_inr": coin.get("total_volume"),
                "day_change_pct": round(coin.get("price_change_percentage_24h_in_currency", 0) or 0, 2),
                "week_change_pct": round(coin.get("price_change_percentage_7d_in_currency", 0) or 0, 2),
                "month_change_pct": round(coin.get("price_change_percentage_30d_in_currency", 0) or 0, 2),
                "ath_inr": coin.get("ath"),
                "ath_change_pct": coin.get("ath_change_percentage"),
                "currency": "INR",
            })

        return results
