from .trip_routes import trip_bp
from .upload_routes import upload_bp
from .compliance_routes import compliance_bp


def register_blueprints(app):
    app.register_blueprint(trip_bp, url_prefix="/api/trips")
    app.register_blueprint(upload_bp, url_prefix="/api/uploads")
    app.register_blueprint(compliance_bp, url_prefix="/api/compliance")
