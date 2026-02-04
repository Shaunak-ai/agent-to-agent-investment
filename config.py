import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyDdCQ7uCdq0uLbZ7JyrrdkHznwdEggHXNs")

# Default stock tickers mapped by sector (BSE/NSE)
SECTOR_STOCKS = {
    "technology": ["TCS.NS", "INFY.NS", "WIPRO.NS", "HCLTECH.NS", "TECHM.NS"],
    "banking": ["HDFCBANK.NS", "ICICIBANK.NS", "SBIN.NS", "KOTAKBANK.NS", "AXISBANK.NS"],
    "healthcare": ["SUNPHARMA.NS", "DRREDDY.NS", "CIPLA.NS", "DIVISLAB.NS", "APOLLOHOSP.NS"],
    "energy": ["RELIANCE.NS", "ONGC.NS", "NTPC.NS", "POWERGRID.NS", "ADANIGREEN.NS"],
    "automobile": ["TATAMOTORS.NS", "MARUTI.NS", "M&M.NS", "BAJAJ-AUTO.NS", "HEROMOTOCO.NS"],
    "fmcg": ["HINDUNILVR.NS", "ITC.NS", "NESTLEIND.NS", "BRITANNIA.NS", "DABUR.NS"],
    "infrastructure": ["LTIM.NS", "ADANIENT.NS", "ULTRACEMCO.NS", "GRASIM.NS", "SHREECEM.NS"],
    "metals": ["TATASTEEL.NS", "HINDALCO.NS", "JSWSTEEL.NS", "VEDL.NS", "COALINDIA.NS"],
}

# Popular crypto tickers
CRYPTO_TICKERS = ["bitcoin", "ethereum", "solana", "cardano", "polkadot", "chainlink", "avalanche-2", "polygon-ecosystem-token"]

# Commodity symbols for yfinance
GOLD_SYMBOL = "GC=F"      # Gold futures
SILVER_SYMBOL = "SI=F"    # Silver futures

# Gold/Silver in INR (MCX-like via yfinance)
GOLD_INR_SYMBOL = "GOLDBEES.NS"    # Gold ETF on NSE (proxy for gold in INR)
SILVER_INR_SYMBOL = "SILVERBEES.NS"  # Silver ETF on NSE (proxy for silver in INR)
