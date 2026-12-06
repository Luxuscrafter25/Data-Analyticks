# Northstar — Data Analytics Platform

A full-stack sales analytics application with a responsive dashboard, REST API and relational database. Built as a practical portfolio project using Python, Flask, SQLAlchemy, SQLite, JavaScript, Chart.js, HTML and CSS.

## Product features

- KPI overview: revenue, orders, units sold and average order value
- Monthly revenue trend and category revenue mix
- Searchable, paginated transaction table
- Create and delete sales records through the UI and API
- Versioned JSON REST API (`/api/v1`)
- CSV sample dataset, bilingual interface labels (English/German)
- SQLAlchemy data model and repository/service layers
- Demo data seeding, Docker setup and automated tests

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Charts | Chart.js |
| Backend | Python 3.10+, Flask |
| ORM / database | SQLAlchemy, SQLite |
| API | REST / JSON |
| Quality | pytest, GitHub Actions |
| Deployment | Docker, Gunicorn |

## Quick start

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

Visit `http://127.0.0.1:5000`.

## Docker

```bash
docker compose up --build
```

## Tests

```bash
pytest -q
```

## Repository map

```text
Data-Analytics-Pro/
├── app/
│   ├── api/              # REST API endpoints
│   ├── repositories/    # Database access
│   ├── services/        # Business logic and analytics
│   ├── web/             # Dashboard routes
│   ├── models.py        # SQLAlchemy models
│   ├── cli.py           # Flask CLI commands
│   └── errors.py        # Error handlers
├── data/                 # Sample CSV dataset
├── docs/                 # Architecture, API and deployment docs
├── locales/              # English and German strings
├── sql/                  # Database schema reference
├── static/               # CSS and JavaScript
├── templates/            # HTML templates
├── tests/                # Automated API tests
├── .github/workflows/    # CI pipeline
├── Dockerfile
├── docker-compose.yml
├── config.py
└── run.py
```

## API overview

- `GET /api/v1/health`
- `GET /api/v1/sales`
- `POST /api/v1/sales`
- `DELETE /api/v1/sales/{id}`
- `GET /api/v1/analytics/overview`
- `GET /api/v1/analytics/monthly`
- `GET /api/v1/analytics/breakdown/{field}`

Full request examples are in [`docs/API.md`](docs/API.md).

## Data

The included sample transactions are fictional and intended for development and demonstration. The application creates a local SQLite database automatically and seeds demo records on first startup.

## Current scope and next steps

This is a portfolio-grade starter application, not a finished enterprise SaaS product. Before a public production deployment, add user authentication, role-based permissions, CSRF protection for browser forms, rate limiting, database migrations, monitoring and managed database backups.

## License

MIT — see [LICENSE](LICENSE).
