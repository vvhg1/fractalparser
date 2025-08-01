from typing import Any, Dict, List

from ..core.interfaces import IParser, IDataExtractor, IOutputFormatter, IRuleLoader
from ..factories.rule_factory import RuleFactory


class BaseParser(IParser):
    """Base implementation of a parser with configurable components."""

    def __init__(
        self,
        rule_loader: IRuleLoader,
        data_extractor: IDataExtractor,
        output_formatter: IOutputFormatter,
    ):
        self.rule_loader = rule_loader
        self.data_extractor = data_extractor
        self.output_formatter = output_formatter

    def parse(self, data: Any, rules: Any, **kwargs) -> str:
        loaded_rules = self.rule_loader.load(rules)
        output_parts = self._parse_recursive(data, loaded_rules, **kwargs)
        return self.output_formatter.format(output_parts)

    def _parse_recursive(
        self, data: Any, rules: List[Dict[str, Any]], context: Dict[str, Any] = None
    ) -> List[str]:
        """Recursive parsing implementation."""
        context = context or {}

        output_parts = []

        if data is None:
            return output_parts

        if isinstance(data, list):
            for i, item in enumerate(data):
                context["index"] = i
                parts = self._parse_recursive(item, rules, context)
                output_parts.extend(parts)

        else:
            for rule_config in rules:
                if not isinstance(rule_config, dict):
                    continue

                if "key" in rule_config:
                    value = self.data_extractor.extract(data, rule_config["key"])
                    if value is not None:
                        rule = RuleFactory.create_rule(rule_config)
                        result = rule.apply(value, context)
                        output_parts.append(result)

                if "children" in rule_config and isinstance(
                    rule_config["children"], list
                ):
                    child_parts = self._parse_recursive(
                        data, rule_config["children"], context
                    )
                    output_parts.extend(child_parts)

        return output_parts
