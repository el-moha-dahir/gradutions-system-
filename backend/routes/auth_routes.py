from flask import Blueprint, render_template, request, redirect, session
from database import db
from models.student import Student

# Blueprint groups all login/register routes together
auth = Blueprint('auth', __name__)


# ---- REGISTER ----

@auth.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name     = request.form['name']
        email    = request.form['email']
        password = request.form['password']

        # Check if this email is already registered
        existing = Student.query.filter_by(email=email).first()

        if existing:
            error = "This email is already registered. Please login."
            return render_template('register.html', error=error)

        # Save new student to the database
        new_student = Student(name=name, email=email, password=password)
        db.session.add(new_student)
        db.session.commit()

        return redirect('/login')

    # GET request - just show the register page
    return render_template('register.html')


# ---- LOGIN ----

@auth.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email    = request.form['email']
        password = request.form['password']

        # Look for a student with this email and password
        student = Student.query.filter_by(email=email, password=password).first()

        if student:
            # Save the student id in session so we know who is logged in
            session['student_id'] = student.id
            return redirect('/dashboard')
        else:
            error = "Wrong email or password. Please try again."
            return render_template('login.html', error=error)

    return render_template('login.html')


# ---- LOGOUT ----

@auth.route('/logout')
def logout():
    session.pop('student_id', None)
    return redirect('/login')
