from database.db import db

class Notice(db.Model):

    __tablename__ = "notices"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)

    content = db.Column(db.Text, nullable=False)

    created_by = db.Column(db.String(100))

    created_at = db.Column(db.String(50))