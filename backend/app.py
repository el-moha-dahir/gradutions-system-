import sys
import os

# Add the backend folder to Python path so imports work correctly
sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask, redirect
from database import db

# Import all route blueprints
from routes.auth_routes    import auth
from routes.student_routes import student
from routes.admin_routes   import admin


# ------------------------------------------------------------------
# Tell Flask where the frontend folder is.
# Our HTML templates are in:  frontend/templates/
# Our CSS files are in:       frontend/static/
# Both folders sit one level above this file (backend/app.py)
# ------------------------------------------------------------------

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

TEMPLATE_FOLDER = os.path.join(BASE_DIR, 'frontend', 'templates')
STATIC_FOLDER   = os.path.join(BASE_DIR, 'frontend', 'static')

# Create Flask app and point it to the frontend folder
app = Flask(__name__, template_folder=TEMPLATE_FOLDER, static_folder=STATIC_FOLDER)

# Secret key is needed for sessions (used for login)
app.secret_key = "mysecretkey123"

# Database file will be saved in the instance folder
DB_PATH = os.path.join(BASE_DIR, 'instance', 'database.db')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + DB_PATH
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Connect the database to the app
db.init_app(app)

# Register all route blueprints so Flask knows about them
app.register_blueprint(auth)
app.register_blueprint(student)
app.register_blueprint(admin)


# Home page just sends the user to login
@app.route('/')
def home():
    return redirect('/login')


# Create all database tables when the app starts
with app.app_context():
    from models.student import Student
    from models.request import Request
    db.create_all()
    print("Database is ready!")
    print("Backend is running.  Serving templates from: frontend/templates/")
    print("                     Serving static files from: frontend/static/")


# Start the Flask app
if __name__ == '__main__':
    app.run(debug=True)
