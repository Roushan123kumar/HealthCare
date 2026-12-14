# Healthcare Backend
Django, DRF, PostgreSQL and JWT. Requires Python 3.10+.

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    cp .env.example .env             # set SECRET_KEY and database values
    docker compose up -d             # or create the database in a local PostgreSQL
    python manage.py migrate
    python manage.py runserver

Run tests (the database user needs CREATEDB): `python manage.py test tests`

## Endpoints (all under /api)
Send `Authorization: Bearer <access>` on everything except register, login and refresh.

| Method | Path | Purpose |
|---|---|---|
| POST | auth/register/ | name, email, password |
| POST | auth/login/ | returns access and refresh tokens |
| POST | auth/refresh/ | new access token from refresh |
| GET, POST | patients/ | list own, add |
| GET, PUT, PATCH, DELETE | patients/<id>/ | manage own patient |
| GET, POST | doctors/ | list all, add |
| GET, PUT, PATCH, DELETE | doctors/<id>/ | changes by creator only |
| GET, POST | mappings/ | list, assign (`patient`, `doctor` ids) |
| GET | mappings/<patient_id>/ | doctors of a patient |
| DELETE | mappings/<id>/ | remove by mapping id |

## Fields
- Patient: name, age, gender (male/female/other); optional phone, address, medical_history
- Doctor: name, specialization, email; optional phone, experience_years

List responses are paginated: `{count, next, previous, results}`.

## Design choices
- Patients and mappings are visible only to the user who created the patient.
- Doctors are readable by any logged-in user, editable only by their creator.
- Register and login are rate limited to 20 requests a minute.

## Postman
Import `postman_collection.json` and run the requests top to bottom; tokens and ids are saved automatically.

## Before production
Set DEBUG=False, serve over HTTPS with a WSGI server such as gunicorn, and use a shared cache for rate limiting.
"# HealthCare" 
