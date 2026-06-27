from database.db import db

class Attendance(db.Model):
    __tablename__ = "attendance"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(db.Integer, nullable=False)

    date = db.Column(db.String(20), nullable=False)

    status = db.Column(db.String(20), nullable=False)