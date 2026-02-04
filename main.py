#!/usr/bin/env python3
"""Multi-Agent Investment Advisor - CLI Entry Point.

A multi-agent system that fetches live market data for BSE/NSE stocks,
Gold, Silver, and Crypto, then uses an LLM to provide diversified
investment recommendations.
"""

import sys
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, FloatPrompt
from rich.markdown import Markdown
from config import SECTOR_STOCKS

console = Console()

AVAILABLE_SECTORS = list(SECTOR_STOCKS.keys())


def print_banner():
    console.print(
        Panel.fit(
            "[bold cyan]Multi-Agent Investment Advisor[/bold cyan]\n"
            "[dim]Powered by specialist agents for Stocks, Gold, Silver & Crypto[/dim]\n"
            "[dim]LLM Analysis via Perplexity Sonar[/dim]",
            border_style="cyan",
        )
    )
    console.print()


def get_user_inputs() -> tuple[float, list[str]]:
    """Collect investment amount and strategy from the user."""

    console.print("[bold]Step 1:[/bold] How much do you want to invest?\n")
    amount = FloatPrompt.ask("  Investment amount (INR)", default=100000.0)

    console.print(f"\n[bold]Step 2:[/bold] Choose your sectors of interest.\n")
    console.print(f"  Available sectors: {', '.join(AVAILABLE_SECTORS)}")
    console.print("  [dim](comma-separated, or 'all' for everything)[/dim]\n")

    sectors_input = Prompt.ask("  Sectors", default="all")

    if sectors_input.strip().lower() == "all":
        sectors = AVAILABLE_SECTORS
    else:
        sectors = [s.strip().lower() for s in sectors_input.split(",")]
        # Validate sectors
        valid = [s for s in sectors if s in AVAILABLE_SECTORS]
        invalid = [s for s in sectors if s not in AVAILABLE_SECTORS]
        if invalid:
            console.print(f"  [yellow]Unknown sectors ignored: {', '.join(invalid)}[/yellow]")
        if not valid:
            console.print("  [yellow]No valid sectors selected, using all.[/yellow]")
            valid = AVAILABLE_SECTORS
        sectors = valid

    console.print(f"\n[green]Investment: INR {amount:,.0f} | Sectors: {', '.join(sectors)}[/green]\n")
    return amount, sectors


def main():
    print_banner()

    try:
        from agents.investment_advisor import InvestmentAdvisor
        advisor = InvestmentAdvisor()
    except ValueError as e:
        console.print(f"[red]Configuration Error:[/red] {e}")
        sys.exit(1)

    amount, sectors = get_user_inputs()

    # Initial comprehensive analysis
    console.print(Panel("[bold]Generating Investment Recommendation[/bold]", border_style="green"))
    advice = advisor.advise(amount=amount, strategy=sectors)
    console.print()
    console.print(Markdown(advice))
    console.print()

    # Interactive Q&A loop
    console.print(
        Panel(
            "[bold cyan]Interactive Mode[/bold cyan]\n"
            "Ask follow-up questions about your investments.\n"
            "Type [bold]'quit'[/bold] to exit, [bold]'new'[/bold] to start fresh.",
            border_style="cyan",
        )
    )

    while True:
        console.print()
        user_input = Prompt.ask("[bold cyan]You[/bold cyan]")

        if user_input.strip().lower() in ("quit", "exit", "q"):
            console.print("\n[dim]Goodbye! Remember to consult a SEBI-registered advisor.[/dim]")
            break

        if user_input.strip().lower() == "new":
            amount, sectors = get_user_inputs()
            console.print(Panel("[bold]Generating New Recommendation[/bold]", border_style="green"))
            advice = advisor.advise(amount=amount, strategy=sectors)
            console.print()
            console.print(Markdown(advice))
            continue

        if not user_input.strip():
            continue

        response = advisor.chat(
            user_query=user_input,
            amount=amount,
            strategy=sectors,
        )
        console.print()
        console.print(Markdown(response))


if __name__ == "__main__":
    main()
