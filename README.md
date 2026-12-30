# GainzFit – Week 1 & Week 2

A responsive Django gym information website with public pages, reusable templates and request forms.

## Project goal
Give GainzFit a website where visitors can learn about the gym and send enquiries, and give the gym one place to manage them.

## Planned user roles
- Visitor: browses information and sends enquiry, tour and training requests.
- Member: logs in to view membership details.
- Trainer: manages a profile and training sessions (planned).
- Staff / admin: manages requests, members and gym content.

## Technology
- Python 3.10+
- Django 5.2 LTS
- SQLite
- Django templates, HTML and CSS

## Week 2 public pages
- Home
- About
- Facilities
- Fitness Programs
- Coaching Services
- Contact

The shared `templates/base.html` contains the responsive site header, navigation, footer, message area and common page structure. Each page extends this base template.

## Enquiry and booking requests
- Membership enquiry requests are saved in the database and visible in Django admin.
- Gym tour requests are saved in the database. Past dates are rejected. Requests still need staff confirmation; they are not instant confirmed bookings.
- Personal training requests are saved in the database and visible in Django admin.

## Setup on Windows
```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py check
python manage.py migrate
python manage.py createsuperuser
python manage.py test
python manage.py runserver
```
Open http://127.0.0.1:8000/ . Admin: http://127.0.0.1:8000/admin/ .

## Before publishing
Replace the generic facility descriptions with confirmed gym information. Add the approved gym address, phone, email, opening hours, program timetable and approved images. The current contact page deliberately does not invent those details. Do not commit `.env`, `.secret_key`, `db.sqlite3`, private media uploads or virtual environments.

## GitHub commit suggestion
`Complete Week 2 public website pages and enquiry forms`

Edit opening hours and contact details in `core/content.py`.
