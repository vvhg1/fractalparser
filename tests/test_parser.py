import pytest

from fractalparser import FractalParser


@pytest.fixture
def sample_json():
    return {
        "enterprise": {
            "name": "USS Enterprise",
            "registry": "NCC-1701",
            "crew": [
                {"name": "Kirk", "rank": "Captain"},
                {"name": "Spock", "rank": "Commander"},
                {"name": "McCoy", "rank": "Lieutenant Commander"},
            ],
        }
    }


@pytest.fixture
def sample_rules():
    return """
    - key: enterprise
      header: true
      children:
        - key: name
          prepend: "🚀 "
        - key: registry
          prepend: "📝 Registry: "
          append: "\\n"
        - key: crew
          header: true
          children:
            - enumerate: true
            - key: name
              prepend: "👤 "
            - key: rank
              prepend: "⭐ "
              append: "\\n"
    """


def test_basic_parsing(sample_json, sample_rules):
    """Test basic parsing functionality."""
    result = FractalParser.parse(sample_json, sample_rules)
    assert "USS Enterprise" in result
    assert "NCC-1701" in result
    assert "Kirk" in result
    assert "Captain" in result


def test_empty_input():
    """Test parsing empty input."""
    result = FractalParser.parse({}, "[]")
    assert result == ""


def test_missing_keys():
    """Test behavior with missing keys."""
    json_data = {"existing": "value"}
    rules = """
    - key: existing
      prepend: "✅ "
    - key: missing
      prepend: "❌ "
    """

    result = FractalParser.parse(json_data, rules)
    assert "✅ value" in result
    assert "❌" not in result


def test_nested_headers():
    """Test nested header levels."""
    json_data = {"level1": {"level2": {"level3": "Deep"}}}

    rules = """
    - key: level1
      header: true
      children:
        - key: level2
          header: true
          children:
            - key: level3
              header: true
    """

    result = FractalParser.parse(json_data, rules, level=1)
    assert "# " in result
    assert "## " in result
    assert "### " in result


def test_list_formatting():
    """Test different list formatting options."""
    json_data = {"items": ["first", "second", "third"]}

    bullet_rules = """
    - key: items
      children:
        - islist: true
    """

    numbered_rules = """
    - key: items
      children:
        - enumerate: true
    """

    bullet_result = FractalParser.parse(json_data, bullet_rules)
    assert "- first" in bullet_result

    numbered_result = FractalParser.parse(json_data, numbered_rules)
    assert "1. first" in numbered_result


def test_rule_decorations():
    """Test various text decorations."""
    json_data = {"text": "decorated"}
    rules = """
    - key: text
      prepend: "【"
      append: "】"
      insert: "❗"
      newlines: 2
    """

    result = FractalParser.parse(json_data, rules)
    assert "【decorated】" in result
    assert "❗" in result
    assert "\n\n" in result


if __name__ == "__main__":
    pytest.main([__file__])
