import json
from pathlib import Path

from backend.utils.constants import RULES_PATH


class RuleEngine:
    @staticmethod
    def load_rules():
        with open(RULES_PATH, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def evaluate_trip(trip):
        rules = RuleEngine.load_rules().get("rules", [])
        issues = []

        for rule in rules:
            if rule.get("type") == "no_overnight" and trip.get("requires_overnight"):
                issues.append(rule.get("message", "Overnight travel not permitted"))

        status = "pass" if not issues else "fail"
        return {"status": status, "issues": issues}
