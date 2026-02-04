# Product Service — TDD + BDD Assignment Pack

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
