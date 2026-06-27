from database.db import db

class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(120), unique=True, nullable=False)

    password = db.Column(db.String(100), nullable=False)

    role = db.Column(db.String(20), nullable=False)

    # NEW FIELDS
    roll_no = db.Column(db.String(20), unique=True)

    department = db.Column(db.String(100))