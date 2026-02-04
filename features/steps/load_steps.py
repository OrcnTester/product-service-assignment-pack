"""Steps for loading initial data into the service."""

import requests
from behave import given


@given("the following products")
def step_impl(context):
    """Load products from a behave table by POSTing into /products."""
    for row in context.table:
        payload = {
            "name": row["name"],
            "description": row["description"],
            "price": float(row["price"]),
            "available": str(row["available"]).lower() in ("true", "1", "yes", "y"),
            "category": row["category"],
        }
        resp = requests.post(f"{context.base_url}/products", json=payload, timeout=10)
        assert resp.status_code == 201, f"Failed to create product: {resp.text}"
