from .core.base import BaseParser
from .strategies.implementations import (
    YAMLRuleLoader,
    JSONDataExtractor,
    MarkdownOutputFormatter,
)


class FractalParser:
    """Modern implementation of the FractalParser using enterprise patterns."""

    @staticmethod
    def parse(
        json_data,
        list_of_keys,
        level=1,
        ignore_none=True,
        ignore_empty_list=True,
        ignore_list=True,
    ):
        """Parse JSON data using YAML rules to create Markdown output."""
        # Create components
        rule_loader = YAMLRuleLoader()
        data_extractor = JSONDataExtractor()
        output_formatter = MarkdownOutputFormatter()

        # Create parser with components
        parser = BaseParser(rule_loader, data_extractor, output_formatter)

        # Parse with context
        context = {
            "level": level,
            "ignore_none": ignore_none,
            "ignore_empty_list": ignore_empty_list,
            "ignore_list": ignore_list,
        }

        return parser.parse(json_data, list_of_keys, **context)
