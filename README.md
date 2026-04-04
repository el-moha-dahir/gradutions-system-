# University Certificate Request System

A beginner Flask project — backend and frontend are kept in separate folders
but communicate through Flask routes and Jinja2 templates.

---

## Project Structure

```
certificate_system/
│
├── backend/                        ← All Python / Flask code lives here
│   ├── app.py                      ← Starts the app, connects frontend + backend
│   ├── database.py                 ← Creates the shared db object
│   ├── models/
│   │   ├── student.py              ← Student table (id, name, email, password)
│   │   └── request.py              ← Request table (id, cert type, status, student_id)
│   └── routes/
│       ├── auth_routes.py          ← /register  /login  /logout
│       ├── student_routes.py       ← /dashboard  /apply
│       └── admin_routes.py         ← /admin/login  /admin/dashboard  /admin/update
│
├── frontend/                       ← All HTML and CSS lives here
│   ├── templates/
│   │   ├── register.html
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── apply.html
│   │   ├── admin_login.html
│   │   └── admin.html
│   └── static/
│       └── css/
│           └── style.css
│
├── instance/
│   └── database.db                 ← SQLite database (created automatically)
│
└── requirements.txt
```

---

## How Frontend and Backend Communicate

The backend (Flask) and frontend (HTML templates) talk to each other in two ways:

1. **Flask renders HTML** — when a user visits a route like `/login`,
   Flask reads the HTML file from `frontend/templates/login.html`
   and sends it to the browser.

2. **HTML forms send data back** — when a student submits a form,
   the browser sends the data to a Flask route (e.g. `POST /login`),
   Flask processes it, updates the database, and redirects to the next page.

This is set up in `app.py` using these two lines:
```python
template_folder = os.path.join(BASE_DIR, 'frontend', 'templates')
static_folder   = os.path.join(BASE_DIR, 'frontend', 'static')
```

---

## How to Run

```bash
# Step 1 - install packages
pip install -r requirements.txt

# Step 2 - go into the backend folder and run the app
cd backend
python app.py

# Step 3 - open in browser
# Student: http://127.0.0.1:5000/
# Admin:   http://127.0.0.1:5000/admin/login
```

---

## Admin Credentials

| Username | Password  |
|----------|-----------|
| admin    | admin123  |

---

## Routes Summary

| Method | URL                      | What it does                    |
|--------|--------------------------|---------------------------------|
| GET    | /register                | Show register form              |
| POST   | /register                | Save new student                |
| GET    | /login                   | Show login form                 |
| POST   | /login                   | Check credentials, start session|
| GET    | /logout                  | Clear session, go to login      |
| GET    | /dashboard               | Show student's requests         |
| GET    | /apply                   | Show certificate form           |
| POST   | /apply                   | Save new certificate request    |
| GET    | /admin/login             | Show admin login form           |
| POST   | /admin/login             | Check admin credentials         |
| GET    | /admin/dashboard         | Show all requests               |
| POST   | /admin/update/<id>       | Update request status           |
| GET    | /admin/logout            | Clear admin session             |
