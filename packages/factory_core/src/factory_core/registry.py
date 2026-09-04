from pathlib import Path
import yaml
from inkborne_schemas import ComponentRule, DependencyRef
from .errors import RightsGateError

class ModelRegistry:
    def __init__(self, rules):
        self.rules = rules

    @classmethod
    def load(cls, path: Path):
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
        rules = {}
        for entry in raw["components"]:
            rule = ComponentRule.model_validate(entry)
            key = (rule.component_id, rule.revision, rule.sha256)
            if key in rules:
                raise RightsGateError("duplicate registry rule")
            rules[key] = rule
        return cls(rules)

    def resolve(self, dependency: DependencyRef):
        try:
            return self.rules[(dependency.component_id, dependency.revision, dependency.sha256)]
        except KeyError as exc:
            raise RightsGateError(f"unregistered dependency {dependency.component_id}") from exc
