from flask import Blueprint, request, jsonify
from backend.models.db import db
from backend.models.trip_model import Trip
from backend.services.compliance_service import ComplianceService

trip_bp = Blueprint("trip", __name__)


@trip_bp.route("/", methods=["POST"])
def create_trip():
    data = request.json or {}
    origin = data.get("origin")
    destination = data.get("destination")
    driver_id = data.get("driver_id")

    if not origin or not destination or not driver_id:
        return jsonify({"error": "origin, destination, and driver_id are required"}), 400

    trip = Trip(origin=origin, destination=destination, driver_id=driver_id)
    db.session.add(trip)
    db.session.commit()

    result = ComplianceService.check_trip(trip)
    return jsonify({"trip_id": trip.id, "status": result["status"], "issues": result["issues"]}), 201


@trip_bp.route("/<int:trip_id>", methods=["GET"])
def get_trip(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    return jsonify(trip.to_dict())
