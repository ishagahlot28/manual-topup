# Manual Topup - Django Prototype

This repository is a scaffold for the **Manual Gaming Top-Up** prototype required by MatrixSols.

## What is included
- Django project `manual_topup`
- App `orders` with a `TopupOrder` model (fields: `game_uid`, `amount`, `payment_utr`, `payment_screenshot`, `status`, `created_at`)
- Simple HTML form to submit top-up requests: `templates/orders/topup_form.html`
- Admin integration to view/update order `status`
- `topupdb.sql` — MySQL `CREATE TABLE` export for the `TopupOrder` table
- `requirements.txt` — packages to install

## Setup (local development)
1. Create a virtualenv and install requirements:
```bash
python -m venv venv
source venv/bin/activate      # Linux / macOS
venv\Scripts\activate         # Windows
pip install -r requirements.txt
```

2. Configure database:
- This project is configured to use **SQLite** by default (quick to run).
- To use **MySQL**, edit `manual_topup/settings.py` DATABASES section and provide your MySQL credentials. Example (replace values):

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "topupdb",
        "USER": "youruser",
        "PASSWORD": "yourpassword",
        "HOST": "localhost",
        "PORT": "3306",
    }
}
```

3. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

4. Create a superuser to access admin:
```bash
python manage.py createsuperuser
```

5. Run development server:
```bash
python manage.py runserver
```

6. Visit:
- Top-up form: `http://127.0.0.1:8000/`
- Admin: `http://127.0.0.1:8000/admin/`

## Files of interest
- `orders/models.py` — `TopupOrder` model definition
- `orders/views.py` — form view and success page
- `orders/templates/orders/topup_form.html` — submission form
- `orders/admin.py` — admin integration to update `status`
- `topupdb.sql` — MySQL `CREATE TABLE` statement

## Deliverables to submit
- Project ZIP (this archive)
- `topupdb.sql` (included)
- `README.md` (this file)
