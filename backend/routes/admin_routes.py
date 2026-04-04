from flask import Blueprint, render_template, request, redirect, session
from database import db
from models.request import Request

# Blueprint for all admin pages
admin = Blueprint('admin', __name__)

# Hardcoded admin login - simple and easy to understand
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"


# ---- ADMIN LOGIN ----

@admin.route('/admin/login', methods=['GET', 'POST'])
def admin_login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        # Check if credentials match the hardcoded values
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['admin'] = True
            return redirect('/admin/dashboard')
        else:
            error = "Wrong admin credentials."
            return render_template('admin_login.html', error=error)

    return render_template('admin_login.html')


# ---- ADMIN DASHBOARD ----

@admin.route('/admin/dashboard')
def admin_dashboard():

    if not session.get('admin'):
        return redirect('/admin/login')

    # Get every request from every student
    all_requests = Request.query.all()

    return render_template('admin.html', requests=all_requests)


# ---- UPDATE REQUEST STATUS ----

@admin.route('/admin/update/<int:req_id>', methods=['POST'])
def update_status(req_id):

    if not session.get('admin'):
        return redirect('/admin/login')

    # Find the request by its id
    req = Request.query.get(req_id)

    # Get the new status from the form
    new_status = request.form['status']

    # Update and save
    req.status = new_status
    db.session.commit()

    return redirect('/admin/dashboard')


# ---- ADMIN LOGOUT ----

@admin.route('/admin/logout')
def admin_logout():
    session.pop('admin', None)
    return redirect('/admin/login')
