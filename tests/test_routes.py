"""Test cases for Product Service routes"""

import json
from service.common.status import HTTP_200_OK, HTTP_201_CREATED, HTTP_204_NO_CONTENT, HTTP_404_NOT_FOUND
from tests.factories import ProductFactory
from service.models import Product


BASE_URL = "/products"


def test_read_a_product(client, app):
    product = ProductFactory()
    product.create()

    resp = client.get(f"{BASE_URL}/{product.id}")
    assert resp.status_code == HTTP_200_OK
    data = resp.get_json()
    assert data["id"] == product.id


def test_update_a_product(client, app):
    product = ProductFactory()
    product.create()

    payload = product.serialize()
    payload["name"] = "New Name"

    resp = client.put(f"{BASE_URL}/{product.id}", json=payload)
    assert resp.status_code == HTTP_200_OK
    data = resp.get_json()
    assert data["name"] == "New Name"


def test_delete_a_product(client, app):
    product = ProductFactory()
    product.create()

    resp = client.delete(f"{BASE_URL}/{product.id}")
    assert resp.status_code == HTTP_204_NO_CONTENT

    resp2 = client.get(f"{BASE_URL}/{product.id}")
    assert resp2.status_code == HTTP_404_NOT_FOUND


def test_list_all_products(client, app):
    for _ in range(3):
        ProductFactory().create()

    resp = client.get(BASE_URL)
    assert resp.status_code == HTTP_200_OK
    data = resp.get_json()
    assert len(data) == 3


def test_list_products_by_name(client, app):
    ProductFactory(name="Widget").create()
    ProductFactory(name="Gadget").create()

    resp = client.get(f"{BASE_URL}?name=Widget")
    assert resp.status_code == HTTP_200_OK
    data = resp.get_json()
    assert len(data) == 1
    assert data[0]["name"] == "Widget"


def test_list_products_by_category(client, app):
    ProductFactory(category="TOOLS").create()
    ProductFactory(category="TOOLS").create()
    ProductFactory(category="FOOD").create()

    resp = client.get(f"{BASE_URL}?category=TOOLS")
    assert resp.status_code == HTTP_200_OK
    data = resp.get_json()
    assert len(data) == 2
    assert all(p["category"] == "TOOLS" for p in data)


def test_list_products_by_availability(client, app):
    ProductFactory(available=True).create()
    ProductFactory(available=True).create()
    ProductFactory(available=False).create()

    resp = client.get(f"{BASE_URL}?available=true")
    assert resp.status_code == HTTP_200_OK
    data = resp.get_json()
    assert len(data) == 2
    assert all(p["available"] is True for p in data)
