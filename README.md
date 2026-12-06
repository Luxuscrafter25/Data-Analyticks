# Data Analytics Dashboard

A full-stack sales analytics dashboard built with Flask, SQLite, HTML, CSS and JavaScript.

## Features
- KPI cards for revenue, orders, units and average order value
- Monthly revenue and product performance charts
- Add and delete sales records through the interface
- SQLite persistence and JSON API endpoints
- Responsive layout and starter demo transactions

## Run locally
Requires Python 3.9+.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000.

## API
- `GET /api/health`
- `GET /api/sales`
- `POST /api/sales`
- `DELETE /api/sales/<id>`
- `GET /api/summary`

SQLite database: `instance/analytics.db` (created automatically).

The included starter transactions are fictional. This is a local starter app, not production-hardened; add authentication, CSRF protection and a production WSGI server before public deployment.
