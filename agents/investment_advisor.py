"""Investment Advisor - Orchestrator agent that coordinates all specialist agents
and uses Perplexity Sonar LLM to produce investment recommendations."""

import json
from openai import OpenAI
from config import PERPLEXITY_API_KEY
from agents.stock_agent import StockAgent
from agents.gold_agent import GoldAgent
from agents.silver_agent import SilverAgent
from agents.crypto_agent import CryptoAgent


class InvestmentAdvisor:
    """Master agent that orchestrates specialist agents and uses Perplexity Sonar
    to analyze market data and produce diversified investment advice."""

    MODEL = "sonar-pro"
    BASE_URL = "https://api.perplexity.ai"

    def __init__(self):
        self.name = "InvestmentAdvisor"
        self.stock_agent = StockAgent()
        self.gold_agent = GoldAgent()
        self.silver_agent = SilverAgent()
        self.crypto_agent = CryptoAgent()

        if not PERPLEXITY_API_KEY:
            raise ValueError(
                "PERPLEXITY_API_KEY not set. "
                "Get your key at https://www.perplexity.ai/settings/api "
                "and add it to your .env file."
            )
        self.client = OpenAI(
            api_key=PERPLEXITY_API_KEY,
            base_url=self.BASE_URL,
        )

    def _call_llm(self, system_prompt: str, user_prompt: str) -> str:
        """Send a request to Perplexity Sonar and return the response text."""
        try:
            response = self.client.chat.completions.create(
                model=self.MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error generating response: {e}"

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

    def _build_prompt(self, amount: float, strategy: list[str], market_data: dict) -> tuple[str, str]:
        """Build the LLM prompt with market data and user preferences.

        Returns:
            Tuple of (system_prompt, user_prompt).
        """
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

        system_prompt = (
            "You are an expert investment advisor for the Indian market. "
            "You analyze live market data and provide diversified portfolio recommendations "
            "across stocks (BSE/NSE), gold, silver, and cryptocurrency. "
            "Always use INR values and recommend consulting a SEBI-registered advisor."
        )

        user_prompt = f"""I want to invest INR {amount:,.0f} with interest in: {', '.join(strategy)}.

Below is LIVE market data collected from specialist agents:

{combined_summary}

RAW DATA (JSON) for deeper analysis:
{json.dumps(raw_data, indent=2, default=str)}

Provide a comprehensive investment recommendation:

1. **Portfolio Allocation**: Suggest what percentage of INR {amount:,.0f} to allocate to:
   - Stocks (specify which ones and why)
   - Gold (physical/ETF)
   - Silver (physical/ETF)
   - Cryptocurrency (specify which ones and why)

2. **Reasoning**: For each allocation, explain WHY based on current market data:
   - Current price trends (daily/monthly changes)
   - Valuations (PE ratios for stocks)
   - Momentum indicators
   - Risk factors

3. **Risk Assessment**: Rate overall portfolio risk (Low/Medium/High) and explain.

4. **Specific Recommendations**: Give exact amounts in INR for each investment.

5. **Important Caveats**: Mention any risks or disclaimers.

Format clearly with sections and bullet points. Be specific with stock names and amounts."""

        return system_prompt, user_prompt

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
            print("\n  Sending data to Perplexity Sonar for analysis...\n")

        # Step 2: Build prompt and query LLM
        system_prompt, user_prompt = self._build_prompt(amount, strategy, market_data)
        return self._call_llm(system_prompt, user_prompt)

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

        system_prompt = (
            "You are an expert investment advisor for the Indian market. "
            "Answer questions using the provided live market data. "
            "Use INR values. Be specific. "
            "This is for educational purposes only — recommend consulting a SEBI-registered advisor."
        )

        user_prompt = f"""I have INR {amount:,.0f} to invest and am interested in: {', '.join(strategy)}.

Here is the latest live market data:

{combined_summary}

My question: {user_query}"""

        if verbose:
            print("  Generating response...\n")

        return self._call_llm(system_prompt, user_prompt)
