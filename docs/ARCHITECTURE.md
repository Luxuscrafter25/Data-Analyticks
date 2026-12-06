# Architecture

The project follows a small layered Flask architecture.

- `app/api`: versioned JSON REST endpoints
- `app/web`: server-rendered dashboard route
- `app/models.py`: SQLAlchemy persistence model
- `app/repositories`: database query and persistence operations
- `app/services`: business rules, analytics and demo data setup
- `templates` and `static`: HTML, CSS and browser-side JavaScript

Request flow: Browser → Flask route → service/repository → SQLAlchemy → SQLite.
