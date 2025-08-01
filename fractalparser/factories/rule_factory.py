from typing import Dict, Any, Type

from ..core.interfaces import IRule
from ..strategies.rules import (
    HeaderRule,
    SimpleValueRule,
    ListRule,
    EnumeratedListRule,
    SeparatorRule,
)


class RuleFactory:
    """Factory for creating rule instances based on configuration."""

    _rule_types: Dict[str, Type[IRule]] = {
        "header": HeaderRule,
        "simple": SimpleValueRule,
        "list": ListRule,
        "enumerate": EnumeratedListRule,
        "separator": SeparatorRule,
    }

    @classmethod
    def create_rule(cls, config: Dict[str, Any]) -> IRule:
        """Create a rule instance based on the configuration."""
        if "header" in config and config["header"]:
            return HeaderRule(config)
        elif "enumerate" in config:
            return EnumeratedListRule(config)
        elif "islist" in config:
            return ListRule(config)
        elif "separator" in config:
            return SeparatorRule(config)
        else:
            return SimpleValueRule(config)
