import re
from flask import Blueprint, render_template, request, redirect, url_for, flash
from extensions import db
from models.employee import Employee
from models.project import Project

employee_bp = Blueprint('employee', __name__)

EMAIL_RE = re.compile(r'^[^@\s]+@[^@\s]+\.[^@\s]+$')

EXPERIENCE_LEVELS = {
    'junior': 'Junior (0-2 years)',
    'mid': 'Mid-level (2-5 years)',
    'senior': 'Senior (5+ years)',
}

TECH_STACKS = {
    'backend': 'Backend Development',
    'frontend': 'Frontend Development',
    'fullstack': 'Full-Stack Development',
    'data': 'Data Engineering',
    'devops': 'DevOps',
    'mobile': 'Mobile Development',
}

DURATIONS = {
    'short': 'Short-term (1-3 months)',
    'medium': 'Medium-term (3-6 months)',
    'long': 'Long-term (6+ months)',
}


@employee_bp.route('/', methods=['GET', 'POST'])
def index():
    projects = Project.query.filter_by(status='active').order_by(Project.name).all()

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        experience_level = request.form.get('experience_level', '').strip()
        tech_stack = request.form.get('tech_stack', '').strip()
        project_ids = request.form.getlist('project_ids')
        preferred_duration = request.form.get('preferred_duration', '').strip()
        additional_skills = request.form.get('additional_skills', '').strip()
        availability_confirmed = request.form.get('availability_confirmed') == 'on'

        errors = []
        if not name:
            errors.append('Full name is required.')
        if not email:
            errors.append('Email address is required.')
        elif not EMAIL_RE.match(email):
            errors.append('Email address is not valid.')
        if not experience_level or experience_level not in EXPERIENCE_LEVELS:
            errors.append('Experience level is required.')
        if not tech_stack or tech_stack not in TECH_STACKS:
            errors.append('Primary technology stack is required.')
        if not project_ids:
            errors.append('At least one project must be selected.')
        if not preferred_duration or preferred_duration not in DURATIONS:
            errors.append('Preferred project duration is required.')
        if not availability_confirmed:
            errors.append('You must confirm your availability for the selected projects.')

        selected_project_ids = [int(p) for p in project_ids if p.isdigit()]

        if errors:
            for error in errors:
                flash(error, 'danger')
            form_data = {
                'name': name, 'email': email, 'experience_level': experience_level,
                'tech_stack': tech_stack, 'preferred_duration': preferred_duration,
                'additional_skills': additional_skills,
                'availability_confirmed': availability_confirmed,
            }
            return render_template(
                'index.html', projects=projects, form_data=form_data,
                selected_project_ids=selected_project_ids,
                experience_levels=EXPERIENCE_LEVELS, tech_stacks=TECH_STACKS, durations=DURATIONS,
            )

        selected_projects = Project.query.filter(Project.id.in_(selected_project_ids)).all()
        employee = Employee.query.filter_by(email=email).first()

        if employee:
            employee.name = name
            employee.experience_level = experience_level
            employee.tech_stack = tech_stack
            employee.preferred_duration = preferred_duration
            employee.additional_skills = additional_skills or None
            employee.availability_confirmed = availability_confirmed
            employee.projects = selected_projects
            flash('Profile updated successfully!', 'success')
        else:
            employee = Employee(
                name=name,
                email=email,
                experience_level=experience_level,
                tech_stack=tech_stack,
                preferred_duration=preferred_duration,
                additional_skills=additional_skills or None,
                availability_confirmed=availability_confirmed,
                projects=selected_projects,
            )
            db.session.add(employee)
            flash('Profile saved successfully!', 'success')

        db.session.commit()
        return redirect(url_for('employee.index', email=email))

    # GET — pre-fill form if email param provided
    email_param = request.args.get('email', '').strip()
    form_data = {}
    selected_project_ids = []

    if email_param:
        employee = Employee.query.filter_by(email=email_param).first()
        if employee:
            form_data = {
                'name': employee.name,
                'email': employee.email,
                'experience_level': employee.experience_level,
                'tech_stack': employee.tech_stack,
                'preferred_duration': employee.preferred_duration,
                'additional_skills': employee.additional_skills or '',
                'availability_confirmed': employee.availability_confirmed,
            }
            selected_project_ids = [p.id for p in employee.projects]

    return render_template(
        'index.html', projects=projects, form_data=form_data,
        selected_project_ids=selected_project_ids,
        experience_levels=EXPERIENCE_LEVELS, tech_stacks=TECH_STACKS, durations=DURATIONS,
    )
