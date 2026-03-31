from extensions import db


class Employee(db.Model):
    __tablename__ = 'employees'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(200), unique=True, nullable=False)
    experience_level = db.Column(db.String(20), nullable=False)
    tech_stack = db.Column(db.String(50), nullable=False)
    preferred_duration = db.Column(db.String(20), nullable=False)
    additional_skills = db.Column(db.String(500), nullable=True)
    availability_confirmed = db.Column(db.Boolean, nullable=False, default=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())

    projects = db.relationship('Project', secondary='employee_projects', back_populates='employees')
