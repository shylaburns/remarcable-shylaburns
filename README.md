# remarcable-shylaburns
Django Take-Home Coding Assignment.

Setup Instructions:

Prereqs:
- Python 3
- pip

- Clone repository
- 'cd remarcable-shylaburns'
- Create and activate a python virtual environment
    - 'python3 -m venv .venv'
    - 'source .venv/bin/activate' (macOS)
- Install dependencies
    - 'pip install -r requirements.txt'
- Apply database migrations
    - 'python manage.py migrate'
- Load initial data
    - 'python manage.py loaddata initial_data'
- Create admin account (optional)
    - 'python manage.py createsuperuser' and follow prompts
- Start server
    - 'python manage.py runserver'


Access application:

http://127.0.0.1:8000/catalog/ --> Product Catalog

http://127.0.0.1:8000/admin/ --> Django Admin
