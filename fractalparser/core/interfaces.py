from abc import ABC, abstractmethod
from typing import Any, Dict, List


class IParser(ABC):
    """Abstract interface for all parsers in the system."""

    @abstractmethod
    def parse(self, data: Any, rules: Any, **kwargs) -> str:
        """Parse the input data according to the rules."""
        pass


class IRule(ABC):
    """Abstract interface for parsing rules."""

    @abstractmethod
    def apply(self, data: Any, context: Dict[str, Any]) -> str:
        """Apply this rule to the input data."""
        pass


class IDataExtractor(ABC):
    """Abstract interface for data extraction strategies."""

    @abstractmethod
    def extract(self, data: Any, key: str) -> Any:
        """Extract data from the input using the given key."""
        pass


class IOutputFormatter(ABC):
    """Abstract interface for output formatting strategies."""

    @abstractmethod
    def format(self, parts: List[str]) -> str:
        """Format the output parts into a final string."""
        pass


class IRuleLoader(ABC):
    """Abstract interface for rule loading strategies."""

    @abstractmethod
    def load(self, source: Any) -> List[Dict[str, Any]]:
        """Load rules from a source."""
        pass
