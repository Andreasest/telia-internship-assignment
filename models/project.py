from extensions import db

employee_projects = db.Table(
    'employee_projects',
    db.Column('employee_id', db.Integer, db.ForeignKey('employees.id'), primary_key=True),
    db.Column('project_id', db.Integer, db.ForeignKey('projects.id'), primary_key=True),
    db.Column('assigned_at', db.DateTime, server_default=db.func.now()),
)


class Project(db.Model):
    __tablename__ = 'projects'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.String(500), nullable=False)
    status = db.Column(db.String(50), nullable=False, default='active')

    employees = db.relationship('Employee', secondary='employee_projects', back_populates='projects')
