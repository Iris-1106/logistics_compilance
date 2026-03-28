from flask import Blueprint, jsonify, request
from backend.services.compliance_service import ComplianceService
from backend.models.trip_model import Trip

compliance_bp = Blueprint("compliance", __name__)


@compliance_bp.route("/trip/<int:trip_id>", methods=["GET"])
def trip_compliance(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    result = ComplianceService.check_trip(trip)
    return jsonify(result)


@compliance_bp.route("/rules", methods=["GET"])
def rules():
    return jsonify(ComplianceService.get_rules())
