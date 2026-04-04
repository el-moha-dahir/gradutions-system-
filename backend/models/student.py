from database import db

# This is the Student table in the database
# Each row in this table is one student

class Student(db.Model):

    id       = db.Column(db.Integer, primary_key=True)
    name     = db.Column(db.String(100))
    email    = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))

    # This connects a student to all their requests
    # So we can write: student.requests  to get all their requests
    requests = db.relationship('Request', backref='student')
