# MyWebsite API

A demo FastAPI application built with Python 3.13.

## Setup

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Run the server

```bash
uvicorn main:app --reload
```

Then visit:
- `GET http://127.0.0.1:8000/` — Returns `"It works!"` and the Python version.
- `GET http://127.0.0.1:8000/demo?name=Alice` — Demo GET endpoint.
- `POST http://127.0.0.1:8000/demo` — Demo POST endpoint accepting `{"name": "...", "description": "..."}`.
- `http://127.0.0.1:8000/docs` — Interactive Swagger UI.

## Run tests

```bash
pytest
```

## Deploying on Namecheap Shared Hosting (cPanel)

In cPanel under **Setup Python App**:
- **Python version**: `3.13`
- **Application startup file**: `passenger_wsgi.py`
- **Application Entry point**: `application`

After creating the app in cPanel, install dependencies in the cPanel virtual environment:

```bash
pip install .
```

