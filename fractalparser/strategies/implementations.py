from typing import Any, Dict, List

from ..core.interfaces import IDataExtractor, IOutputFormatter, IRuleLoader
import yaml


class YAMLRuleLoader(IRuleLoader):
    """Loads rules from YAML format."""

    def load(self, source: Any) -> List[Dict[str, Any]]:
        if isinstance(source, str):
            try:
                return yaml.safe_load(source)
            except Exception as e:
                raise ValueError(f"Failed to load YAML rules: {e}")
        elif isinstance(source, list):
            return source
        else:
            raise ValueError(f"Unsupported rules format: {type(source)}")


class JSONDataExtractor(IDataExtractor):
    """Extracts data from JSON-like structures."""

    def extract(self, data: Any, key: str) -> Any:
        if isinstance(data, dict):
            return data.get(key)
        return None


class MarkdownOutputFormatter(IOutputFormatter):
    """Formats output parts as Markdown."""

    def format(self, parts: List[str]) -> str:
        return "".join(str(part) for part in parts)
