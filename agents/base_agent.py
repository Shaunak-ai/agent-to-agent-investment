"""Base Agent - Abstract interface for all specialist agents."""

from abc import ABC, abstractmethod


class BaseAgent(ABC):
    """Base class for all investment specialist agents."""

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def fetch_data(self, **kwargs) -> dict:
        """Fetch market data relevant to this agent's domain."""
        ...

    @abstractmethod
    def summarize(self, data: dict) -> str:
        """Produce a human-readable summary of the fetched data."""
        ...

    def run(self, **kwargs) -> dict:
        """Execute the agent: fetch data and produce a summary."""
        data = self.fetch_data(**kwargs)
        summary = self.summarize(data)
        return {"agent": self.name, "data": data, "summary": summary}
