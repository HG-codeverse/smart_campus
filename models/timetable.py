from database.db import db

class Timetable(db.Model):
    __tablename__ = "timetable"

    id = db.Column(db.Integer, primary_key=True)

    day = db.Column(db.String(20))

    subject = db.Column(db.String(100))

    time_slot = db.Column(db.String(50))