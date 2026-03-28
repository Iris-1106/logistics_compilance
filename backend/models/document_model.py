from backend.models.db import db


class Document(db.Model):
    __tablename__ = "documents"
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255), nullable=False)
    path = db.Column(db.String(500), nullable=False)

    def to_dict(self):
        return {"id": self.id, "filename": self.filename, "path": self.path}
