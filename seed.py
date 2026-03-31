"""
Run once to populate the database with the initial project list.
Usage: python seed.py
"""
from app import create_app
from extensions import db
from models.project import Project

PROJECTS = [
    {
        'name': 'Customer Portal Redesign',
        'description': 'Redesign the customer-facing portal with modern UI/UX principles.',
        'status': 'active',
    },
    {
        'name': 'Data Pipeline Migration',
        'description': 'Migrate legacy ETL pipelines to a modern cloud-based data platform.',
        'status': 'active',
    },
    {
        'name': 'Mobile App Enhancement',
        'description': 'Add new features and performance improvements to the mobile application.',
        'status': 'active',
    },
    {
        'name': 'Internal Analytics Dashboard',
        'description': 'Build an internal dashboard for tracking key business metrics.',
        'status': 'active',
    },
    {
        'name': 'API Gateway Implementation',
        'description': 'Design and implement a centralised API gateway for microservices.',
        'status': 'active',
    },
    {
        'name': 'Cloud Infrastructure Setup',
        'description': 'Set up and configure cloud infrastructure for scalable deployments.',
        'status': 'active',
    },
    {
        'name': 'E-commerce Platform Update',
        'description': 'Update the e-commerce platform with new payment integrations and features.',
        'status': 'active',
    },
    {
        'name': 'Reporting System Automation',
        'description': 'Automate the generation and distribution of business reports.',
        'status': 'active',
    },
    {
        'name': 'Microservices Architecture Transition',
        'description': 'Transition monolithic systems to a microservices-based architecture.',
        'status': 'active',
    },
    {
        'name': 'Customer Data Platform Integration',
        'description': 'Integrate customer data sources into a unified data platform.',
        'status': 'active',
    },
]


def seed():
    app = create_app()
    with app.app_context():
        existing = Project.query.count()
        if existing > 0:
            print(f'Projects already have values ({existing} found). Skipping.')
            return
        for project_data in PROJECTS:
            db.session.add(Project(**project_data))
        db.session.commit()
        print(f'Added {len(PROJECTS)} projects successfully.')


if __name__ == '__main__':
    seed()
