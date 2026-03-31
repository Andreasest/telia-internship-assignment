# Telia Project Assignment App

A Flask web application for managing internal project assignments. Employees can register their profile, select projects they're interested in, and update their information at any time.

## Tech Stack

| Layer    | Technology  | Reason                                                          |
| -------- | ----------- | --------------------------------------------------------------- |
| Backend  | Flask       | Lightweight, minimal boilerplate                                |
| ORM      | SQLAlchemy  | Lets you work with Python objects instead of raw SQL            |
| Database | SQLite      | Simple lightweight filebased database, good for a small project |
| Frontend | Bootstrap 5 | Easy to use css library                                         |

## Project Structure

```
app.py              – starts the app
extensions.py       – database setup
seed.py             – adds the projects to the database
dump.py             – exports the database to a file
requirements.txt    – list of dependencies
models/
    employee.py     – employee table definition
    project.py      – project table definition
routes/
    employee.py     – form logic (show, validate, save, update)
templates/
    index.html      – the HTML page
```

## Setup

```bash
# 1. Create and activate a virtual environment
python -m venv venv

# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Populate the database with the available projects
python seed.py

# 4. Run the development server
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Usage

- **New user** — fill in the form and submit. A new profile is created.
- **Returning user** — enter your email in the "Already registered?" field at the top and click "Load Profile". Your saved data pre-fills the form. Edit anything and submit to update your profile (INSERT or UPDATE based on email lookup).
- After saving, the form reloads pre-filled with your data.

## Validation

The form validates on both the frontend and the backend.

- **Frontend** – checks required fields, email format, project selection and duration before the form is submitted
- **Backend** – validates everything again server-side in case the browser checks are bypassed

If something is wrong, an error message appears at the top of the form and all entered values are kept so the user doesn't have to retype everything.

## Database Dump

To initiate the database dump run:

```bash
python dump.py   # writes dump.sql to the project folder
```
