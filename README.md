# remarcable-shylaburns
Django Take-Home Coding Assignment.

Prereqs:
- Python 3
- pip

Setup Instructions:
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
    - Sample data was manually populated through Django admin and exported to a JSON fixture for reproducibility
- Create an admin account (optional)
    - 'python manage.py createsuperuser' and follow prompts
- Start server
    - 'python manage.py runserver'


Access application:

http://127.0.0.1:8000/catalog/ --> Product Catalog

http://127.0.0.1:8000/admin/ --> Django Admin


Assumptions:
- Every product has exactly 1 category
- A product can have 0 or multiple tags
- Categories can't be deleted if they have associated products
- Tags can be delete even if they have associated products
- Multiple tag filters are evaluated using OR logic
- Resetting filters preserves the existing description search

Implementation:
- The frontend uses HTML, CSS and JavaScript without additional frontend frameworks to keep the implementation lightweight
- Used SQLite

AI Usage:
Apart from what's documented in the GitHub repository using 'CHATGPT' tags, I used ChatGPT to:
- Create the list of 20 products, 5 categories, and 10 tags (with Electrical/Construction companies in mind), which I manually populated through Django admin.
- Identify relevant test scenarios for model relationships, form validation, and view functionality
- Assisted with understanding the Django documentation on the form validation process and accessing validated values through cleaned_data.
