# Event Management API (DRF) - Project Skeleton

This is a minimal Django project skeleton for the Event Management System assignment.
It contains an `events` app with models, serializers, viewsets, permissions, tests, and JWT auth setup.

## Quickstart (development)
1. Create and activate virtualenv:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Apply migrations and create superuser:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```
3. Run development server:
   ```bash
   python manage.py runserver
   ```
4. Obtain JWT token:
   POST /api/token/ with username/password to get access and refresh tokens.

## Notes
- This skeleton uses sqlite for simplicity.
- Update `SECRET_KEY` and `DEBUG` in production.
