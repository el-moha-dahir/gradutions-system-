from database import db

# This is the Request table in the database
# Each row is one certificate request made by a student

class Request(db.Model):

    id               = db.Column(db.Integer, primary_key=True)
    certificate_type = db.Column(db.String(100))

    # Status starts as "In Progress" by default
    status           = db.Column(db.String(50), default="In Progress")

    # Foreign key links this request to the student who made it
    student_id       = db.Column(db.Integer, db.ForeignKey('student.id'))
