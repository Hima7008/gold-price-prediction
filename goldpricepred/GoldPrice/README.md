# GoldPrice

Django app that predicts the gold (GLD) price from SPX, USO, SLV and EUR/USD using a Random Forest model.

## Run
```
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/

- Users: register at `/register`, then log in and predict at `/data`.
- Admin dashboard: `/adminlogin` (default `admin` / `admin`; override with env vars `GOLDPRICE_ADMIN_USER`, `GOLDPRICE_ADMIN_PASS`).
