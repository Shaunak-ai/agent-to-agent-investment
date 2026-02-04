# Multi-Agent Investment Advisor

A multi-agent system that provides diversified investment recommendations across **BSE/NSE Stocks**, **Gold**, **Silver**, and **Cryptocurrency** using live market data and LLM-powered analysis.

## Architecture

```
User Input (Amount + Strategy)
        │
        ▼
┌─────────────────────────┐
│   Investment Advisor     │  ← Orchestrator (Gemini LLM)
│   (Master Agent)         │
└─────┬───┬───┬───┬───────┘
      │   │   │   │
      ▼   ▼   ▼   ▼
   Stock Gold Silver Crypto
   Agent Agent Agent  Agent
      │   │   │   │
      ▼   ▼   ▼   ▼
  yfinance  yfinance  CoinGecko
  (BSE/NSE) (Futures) (Free API)
```

### Agents

| Agent | Role | Data Source |
|-------|------|-------------|
| **StockAgent** | Fetches BSE/NSE stock prices, PE ratios, market caps | Yahoo Finance (`yfinance`) |
| **GoldAgent** | Fetches international gold futures + Indian Gold ETF | Yahoo Finance (`yfinance`) |
| **SilverAgent** | Fetches international silver futures + Indian Silver ETF | Yahoo Finance (`yfinance`) |
| **CryptoAgent** | Fetches top crypto prices, market caps, trends | CoinGecko Free API |
| **InvestmentAdvisor** | Orchestrates all agents, analyzes data via LLM | Google Gemini |

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Get a Gemini API key

Get a free API key at [Google AI Studio](https://aistudio.google.com/apikey).

### 3. Configure environment

```bash
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY
```

### 4. Run

```bash
python main.py
```

## Usage

1. Enter your investment amount (INR)
2. Select sectors of interest (technology, banking, healthcare, energy, automobile, fmcg, infrastructure, metals)
3. Get a comprehensive investment recommendation with allocation across stocks, gold, silver, and crypto
4. Ask follow-up questions in interactive mode

## Supported Sectors

- `technology` - TCS, Infosys, Wipro, HCL Tech, Tech Mahindra
- `banking` - HDFC Bank, ICICI Bank, SBI, Kotak Bank, Axis Bank
- `healthcare` - Sun Pharma, Dr. Reddy's, Cipla, Divi's Labs, Apollo Hospitals
- `energy` - Reliance, ONGC, NTPC, Power Grid, Adani Green
- `automobile` - Tata Motors, Maruti, M&M, Bajaj Auto, Hero MotoCorp
- `fmcg` - HUL, ITC, Nestle India, Britannia, Dabur
- `infrastructure` - LTIMindtree, Adani Enterprises, UltraTech Cement, Grasim, Shree Cement
- `metals` - Tata Steel, Hindalco, JSW Steel, Vedanta, Coal India

## Disclaimer

This tool is for **educational purposes only**. Always consult a SEBI-registered investment advisor before making investment decisions.
