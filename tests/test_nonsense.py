import json
import pytest
from unittest.mock import Mock, patch

from fractalparser.core.interfaces import (
    IRule,
    IDataExtractor,
    IOutputFormatter,
    IRuleLoader,
)
from fractalparser.strategies.rules import (
    HeaderRule,
    SimpleValueRule,
    ListRule,
    EnumeratedListRule,
)
from fractalparser.strategies.implementations import YAMLRuleLoader, JSONDataExtractor
from fractalparser import FractalParser


def test_parser_handles_recursive_fractals():
    """Test that parser doesn't get lost in its own recursion."""
    fractal_json = {
        "fractal": {"fractal": {"fractal": "🌀 We need to parse deeper 🌀"}}
    }

    fractal_rules = """
    - key: fractal
      children:
        - key: fractal
          children:
            - key: fractal
              prepend: "🎭 "
    """

    result = FractalParser.parse(fractal_json, fractal_rules)
    assert "🎭" in result
    assert "deeper" in result


def test_quantum_superposition_data():
    """Test parsing data that may or may not exist until observed."""
    schrodingers_json = {
        "cat": {
            "state": "simultaneously alive and dead",
            "observation": None,
            "probability": "∞",
        }
    }

    quantum_rules = """
    - key: cat
      children:
        - key: state
          prepend: "📊 Quantum State: "
        - key: observation
          prepend: "👀 Observed: "
        - key: probability
          prepend: "🎲 P(cat): "
    """

    result = FractalParser.parse(schrodingers_json, quantum_rules)
    assert "alive and dead" in result
    assert "P(cat): ∞" in result


def test_parsing_void():
    """Test parsing the void itself."""
    void_json = {
        "void": None,
        "abyss": "",
        "nothing": [],
        "empty": {},
    }

    existential_rules = """
    - key: void
      prepend: "⬛ "
    - key: abyss
      prepend: "🕳️ "
    - key: nothing
      prepend: "❌ "
    - key: empty
      prepend: "📭 "
    """

    result = FractalParser.parse(void_json, existential_rules)
    assert "⬛" in result  # The void is present
    assert "🕳️" in result  # The abyss gazes also


@pytest.mark.parametrize(
    "emoji,meaning",
    [
        ("🦄", "unicorn"),
        ("🌈", "rainbow"),
        ("🍕", "pizza"),
        ("🤖", "robot"),
    ],
)
def test_emoji_preservation(emoji, meaning):
    """Test that emojis survive the parsing process."""
    emoji_json = {"test": f"This {emoji} means {meaning}"}

    emoji_rules = """
    - key: test
      prepend: "✨ "
    """

    result = FractalParser.parse(emoji_json, emoji_rules)
    assert emoji in result
    assert meaning in result


def test_infinite_list_handling():
    """Test handling lists that try to go on forever."""
    infinite_json = {"fibonacci": [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, "...∞"]}

    infinite_rules = """
    - key: fibonacci
      children:
        - enumerate: true
        - prepend: "🔢 "
    """

    result = FractalParser.parse(infinite_json, infinite_rules)
    assert "🔢" in result
    assert "∞" in result


def test_mock_rule_factory():
    """Test that our RuleFactory creates rules and not exceptions."""
    mock_rule = Mock(spec=IRule)
    mock_rule.apply.return_value = "🎭 Mocked!"

    with patch(
        "fractalparser.factories.rule_factory.RuleFactory.create_rule"
    ) as mock_create:
        mock_create.return_value = mock_rule

        test_json = {"test": "value"}
        test_rules = """
        - key: test
          header: true
        """

        result = FractalParser.parse(test_json, test_rules)
        assert "🎭 Mocked!" in result


def test_yaml_loader_handles_chaos():
    """Test that YAMLRuleLoader can handle chaotic input."""
    chaos_yaml = """
    - key: order
      prepend: "📊"
    - key: chaos
      prepend: "🌪️"
    - ⚡: lightning
      🔥: fire
    - null
    - []
    - {}
    """

    loader = YAMLRuleLoader()
    rules = loader.load(chaos_yaml)
    assert isinstance(rules, list)
    assert any(isinstance(r, dict) for r in rules)


def test_json_extractor_handles_nested_nightmares():
    """Test JSONDataExtractor with deeply nested structures."""
    nightmare_json = {
        "dream": {"within": {"a": {"dream": {"within": {"a": {"dream": "😴"}}}}}}
    }

    extractor = JSONDataExtractor()
    assert extractor.extract(nightmare_json, "dream") is not None


def test_header_rule_handles_extreme_levels():
    """Test HeaderRule with extreme header levels."""
    config = {"header": True, "addlevel": 42}
    rule = HeaderRule(config)
    result = rule.apply("Deep heading", {"level": 1})
    assert result.startswith("#" * 43)


def test_list_rule_with_strange_inputs():
    """Test ListRule with unconventional inputs."""
    strange_inputs = [
        None,
        "",
        "🦄",
        ["nested", "list"],
        {"nested": "dict"},
        42,
        3.14159,
        True,
        False,
        object(),
    ]

    rule = ListRule({})
    for input_value in strange_inputs:
        result = rule.apply(input_value, {})
        assert result.startswith("- ")


if __name__ == "__main__":
    pytest.main([__file__])
