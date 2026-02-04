"""Investment Advisor - Orchestrator agent that coordinates all specialist agents
and uses an LLM to produce investment recommendations."""

import json
from google import genai
from config import GEMINI_API_KEY
from agents.stock_agent import StockAgent
from agents.gold_agent import GoldAgent
from agents.silver_agent import SilverAgent
from agents.crypto_agent import CryptoAgent


class InvestmentAdvisor:
    """Master agent that orchestrates specialist agents and uses Gemini LLM
    to analyze market data and produce diversified investment advice."""

    MODEL = "gemini-2.0-flash"

    def __init__(self):
        self.name = "InvestmentAdvisor"
        self.stock_agent = StockAgent()
        self.gold_agent = GoldAgent()
        self.silver_agent = SilverAgent()
        self.crypto_agent = CryptoAgent()

        if not GEMINI_API_KEY:
            raise ValueError(
                "GEMINI_API_KEY not set. "
                "Get a free key at https://aistudio.google.com/apikey "
                "and add it to your .env file."
            )
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    def _collect_market_data(self, sectors: list[str] | None = None, verbose: bool = True) -> dict:
        """Run all specialist agents and collect their data.

        Args:
            sectors: Stock sectors of interest (e.g., ["technology", "banking"]).
            verbose: If True, print progress updates.
        """
        results = {}

        if verbose:
            print("  [1/4] Fetching BSE/NSE stock data...")
        results["stocks"] = self.stock_agent.run(sectors=sectors)

        if verbose:
            print("  [2/4] Fetching gold prices...")
        results["gold"] = self.gold_agent.run()

        if verbose:
            print("  [3/4] Fetching silver prices...")
        results["silver"] = self.silver_agent.run()

        if verbose:
            print("  [4/4] Fetching cryptocurrency data...")
        results["crypto"] = self.crypto_agent.run()

        return results

    def _build_prompt(self, amount: float, strategy: list[str], market_data: dict) -> str:
        """Build the LLM prompt with market data and user preferences."""

        # Collect all summaries
        summaries = []
        for key in ["stocks", "gold", "silver", "crypto"]:
            agent_result = market_data.get(key, {})
            summaries.append(agent_result.get("summary", f"No data for {key}"))

        combined_summary = "\n\n".join(summaries)

        # Serialize raw data for deeper analysis
        raw_data = {}
        for key in ["stocks", "gold", "silver", "crypto"]:
            agent_result = market_data.get(key, {})
            raw_data[key] = agent_result.get("data", {})

        prompt = f"""You are an expert investment advisor for the Indian market.
A user wants to invest INR {amount:,.0f} with interest in the following sectors/domains: {', '.join(strategy)}.

Below is the LIVE market data collected from multiple specialist agents:

{combined_summary}

RAW DATA (JSON) for deeper analysis:
{json.dumps(raw_data, indent=2, default=str)}

Based on this real-time data, provide a comprehensive investment recommendation:

1. **Portfolio Allocation**: Suggest what percentage of INR {amount:,.0f} to allocate to:
   - Stocks (specify which ones and why)
   - Gold (physical/ETF)
   - Silver (physical/ETF)
   - Cryptocurrency (specify which ones and why)

2. **Reasoning**: For each allocation, explain WHY based on the current market data:
   - Current price trends (daily/monthly changes)
   - Valuations (PE ratios for stocks)
   - Momentum indicators
   - Risk factors

3. **Risk Assessment**: Rate overall portfolio risk (Low/Medium/High) and explain.

4. **Specific Recommendations**: Give exact amounts in INR for each investment.

5. **Important Caveats**: Mention any risks or disclaimers.

Format your response clearly with sections and bullet points.
Use INR values throughout. Be specific with stock names and amounts.
Remember: This is for educational purposes. Always recommend consulting a SEBI-registered advisor."""

        return prompt

    def advise(self, amount: float, strategy: list[str], verbose: bool = True) -> str:
        """Generate investment advice based on live market data.

        Args:
            amount: Total amount in INR to invest.
            strategy: List of sectors/domains of interest
                      (e.g., ["technology", "banking", "healthcare"]).
            verbose: Print progress updates.

        Returns:
            LLM-generated investment recommendation string.
        """
        if verbose:
            print(f"\nAnalyzing markets for INR {amount:,.0f} investment...")
            print(f"Strategy focus: {', '.join(strategy)}\n")

        # Step 1: Collect data from all specialist agents
        market_data = self._collect_market_data(sectors=strategy, verbose=verbose)

        if verbose:
            print("\n  Sending data to AI advisor for analysis...\n")

        # Step 2: Build prompt and query LLM
        prompt = self._build_prompt(amount, strategy, market_data)

        try:
            response = self.client.models.generate_content(
                model=self.MODEL, contents=prompt
            )
            return response.text
        except Exception as e:
            return f"Error generating advice: {e}"

    def chat(self, user_query: str, amount: float, strategy: list[str], verbose: bool = True) -> str:
        """Handle a free-form user question with market context.

        Args:
            user_query: The user's question about investments.
            amount: Investment amount in INR.
            strategy: Sectors/domains of interest.
            verbose: Print progress updates.

        Returns:
            LLM-generated response addressing the user's query.
        """
        if verbose:
            print("\n  Gathering latest market data to answer your question...\n")

        market_data = self._collect_market_data(sectors=strategy, verbose=verbose)

        summaries = []
        for key in ["stocks", "gold", "silver", "crypto"]:
            agent_result = market_data.get(key, {})
            summaries.append(agent_result.get("summary", ""))

        combined_summary = "\n\n".join(summaries)

        prompt = f"""You are an expert investment advisor for the Indian market.

The user has INR {amount:,.0f} to invest and is interested in: {', '.join(strategy)}.

Here is the latest live market data:

{combined_summary}

The user asks: "{user_query}"

Provide a detailed, data-driven answer using the market data above.
Use INR values. Be specific with recommendations.
Disclaimer: This is for educational purposes only. Recommend consulting a SEBI-registered advisor."""

        if verbose:
            print("  Generating response...\n")

        try:
            response = self.client.models.generate_content(
                model=self.MODEL, contents=prompt
            )
            return response.text
        except Exception as e:
            return f"Error generating response: {e}"
