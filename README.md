# Product Service — TDD + BDD Assignment Pack
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-API-000000?style=flat&logo=flask&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?style=flat&logo=sqlalchemy&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Tests-0A9EDC?style=flat&logo=pytest&logoColor=white)
![Behave](https://img.shields.io/badge/Behave-BDD-2E7D32?style=flat)
![TDD](https://img.shields.io/badge/TDD-Driven-6C5CE7?style=flat)
![BDD](https://img.shields.io/badge/BDD-Scenarios-00B894?style=flat)
![REST](https://img.shields.io/badge/REST-API-1F6FEB?style=flat)
![Microservices](https://img.shields.io/badge/Microservices-Architecture-111827?style=flat)

This zip contains a complete minimal Product Catalog microservice with:
- Flask REST API (`service/routes.py`)
- SQLAlchemy model (`service/models.py`)
- Pytest test suites (`tests/test_models.py`, `tests/test_routes.py`)
- Factory for fake products (`tests/factories.py`)
- Behave BDD scenarios + step defs (`features/products.feature`, `features/steps/load_steps.py`, `features/steps/web_steps.py`)
- Minimal UI page for Selenium-based BDD web steps (`service/templates/index.html`)

## Quick start (local)
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python wsgi.py
```

API base: http://localhost:5000  
UI: http://localhost:5000/

## Run tests
```bash
pytest -q
```

## Run BDD
> Requires Chrome + chromedriver installed and on PATH.
```bash
behave
```

### Environment variables
- `BDD_BASE_URL` (default: http://localhost:5000)
- `BDD_WEB_URL`  (default: http://localhost:5000/)
