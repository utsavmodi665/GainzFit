# GainzFit — Week 1 Project Setup

A Django foundation for a gym website and management platform.

## Included in this week
- Django project configuration and SQLite database.
- Nine focused Django apps: `core`, `accounts`, `members`, `trainers`,
  `fitness_programs`, `membership_enquiries`, `gym_tours`,
  `personal_training`, and `administration`.
- Shared templates, static CSS, and media upload configuration.
- Home page and initial navigation.
- Django authentication pages (registration, login, logout).
- Login protection for the member area and staff-only protection for the dashboard.
- Initial automated tests for routes, form validation, and access permissions.

Feature-specific data models and booking/enquiry workflows are intentionally left
for their implementation weeks; this Week 1 task establishes the project structure.

## Windows setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py test
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Create an admin user

```powershell
python manage.py createsuperuser
```

Then visit http://127.0.0.1:8000/admin/

## GitHub safety
`.env`, `.secret_key`, local SQLite database, virtual environments, and uploaded
media files are excluded by `.gitignore`. Do not commit real credentials.
The settings module generates a local development secret key when
`DJANGO_SECRET_KEY` is not supplied. Before deployment, set a strong secret key,
set `DJANGO_DEBUG=False`, and configure `DJANGO_ALLOWED_HOSTS`.
