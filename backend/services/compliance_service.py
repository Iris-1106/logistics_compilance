from backend.services.rule_engine import RuleEngine


class ComplianceService:
    @staticmethod
    def check_trip(trip):
        obj = {
            "id": trip.id,
            "origin": trip.origin,
            "destination": trip.destination,
            "driver_id": trip.driver_id,
            "requires_overnight": trip.requires_overnight,
        }
        return RuleEngine.evaluate_trip(obj)

    @staticmethod
    def get_rules():
        return RuleEngine.load_rules()
