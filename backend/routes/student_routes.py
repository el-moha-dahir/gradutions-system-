from flask import Blueprint, render_template, request, redirect, session
from database import db
from models.student import Student
from models.request import Request

# Blueprint for all student pages
student = Blueprint('student', __name__)


# ---- DASHBOARD ----

@student.route('/dashboard')
def dashboard():

    # If student is not logged in, send them to login
    if 'student_id' not in session:
        return redirect('/login')

    student_id = session['student_id']

    # Get the student object from the database
    current_student = Student.query.get(student_id)

    # Get all requests this student has made
    my_requests = Request.query.filter_by(student_id=student_id).all()

    return render_template('dashboard.html', student=current_student, requests=my_requests)


# ---- APPLY FOR CERTIFICATE ----

@student.route('/apply', methods=['GET', 'POST'])
def apply():

    if 'student_id' not in session:
        return redirect('/login')

    if request.method == 'POST':

        certificate_type = request.form['certificate_type']
        student_id       = session['student_id']

        # Create a new request and save it
        new_request = Request(certificate_type=certificate_type, student_id=student_id)
        db.session.add(new_request)
        db.session.commit()

        # Go back to dashboard after applying
        return redirect('/dashboard')

    return render_template('apply.html')
