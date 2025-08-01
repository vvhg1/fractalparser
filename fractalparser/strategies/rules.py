from typing import Any, Dict

from ..core.interfaces import IRule


class BaseRule(IRule):
    """Base class for all rules providing common functionality."""

    def __init__(self, config: Dict[str, Any]):
        self.config = config

    def _get_value(self, data: Any) -> str:
        """Convert data to string representation."""
        return str(data) if data is not None else ""

    def _apply_decorations(self, value: str, context: Dict[str, Any]) -> str:
        """Apply common decorations like prepend, append, etc."""
        result = value

        if "prepend" in self.config:
            result = self.config["prepend"] + result

        if "append" in self.config:
            result += self.config["append"]

        if "insert" in self.config:
            result += self.config["insert"]

        if "newlines" in self.config:
            result += "\n" * self.config["newlines"]

        return result


class HeaderRule(BaseRule):
    """Rule for handling header formatting."""

    def apply(self, data: Any, context: Dict[str, Any]) -> str:
        level = context.get("level", 1)
        if "addlevel" in self.config:
            level += self.config["addlevel"]

        value = self._get_value(data)
        header = f"{'#' * level} {value}"
        return self._apply_decorations(header, context)


class SimpleValueRule(BaseRule):
    """Rule for handling simple value formatting."""

    def apply(self, data: Any, context: Dict[str, Any]) -> str:
        value = self._get_value(data)
        if "printkey" in self.config and self.config["printkey"]:
            value = f"{self.config['key']}: {value}"
        return self._apply_decorations(value, context)


class ListRule(BaseRule):
    """Rule for handling list item formatting."""

    def apply(self, data: Any, context: Dict[str, Any]) -> str:
        value = self._get_value(data)
        return self._apply_decorations(f"- {value}", context)


class EnumeratedListRule(BaseRule):
    """Rule for handling enumerated list item formatting."""

    def apply(self, data: Any, context: Dict[str, Any]) -> str:
        index = context.get("index", 0)
        value = self._get_value(data)
        return self._apply_decorations(f"{index + 1}. {value}", context)


class SeparatorRule(BaseRule):
    """Rule for handling separators."""

    def apply(self, data: Any, context: Dict[str, Any]) -> str:
        if self.config.get("separator") is True:
            return "\n---\n"
        return self.config.get("separator", "")
