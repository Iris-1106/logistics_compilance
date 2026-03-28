from backend.models.db import db


class Trip(db.Model):
    __tablename__ = "trips"
    id = db.Column(db.Integer, primary_key=True)
    origin = db.Column(db.String(255), nullable=False)
    destination = db.Column(db.String(255), nullable=False)
    driver_id = db.Column(db.String(100), nullable=False)
    requires_overnight = db.Column(db.Boolean, default=False)

    def to_dict(self):
        return {
            "id": self.id,
            "origin": self.origin,
            "destination": self.destination,
            "driver_id": self.driver_id,
            "requires_overnight": self.requires_overnight,
        }
