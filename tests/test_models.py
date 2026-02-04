"""Test cases for Product Model"""

from service.models import Product, db
from tests.factories import ProductFactory


def test_read_a_product(app):
    product = ProductFactory()
    product.create()

    found = Product.find(product.id)
    assert found is not None
    assert found.id == product.id
    assert found.name == product.name


def test_update_a_product(app):
    product = ProductFactory()
    product.create()

    product.name = "Updated Name"
    product.update()

    found = Product.find(product.id)
    assert found.name == "Updated Name"


def test_delete_a_product(app):
    product = ProductFactory()
    product.create()

    product_id = product.id
    product.delete()

    assert Product.find(product_id) is None


def test_list_all_products(app):
    for _ in range(5):
        ProductFactory().create()

    products = Product.all()
    assert len(products) == 5


def test_find_by_name(app):
    target = ProductFactory(name="Widget")
    target.create()

    ProductFactory(name="Gadget").create()

    results = Product.find_by_name("Widget")
    assert len(results) == 1
    assert results[0].name == "Widget"


def test_find_by_category(app):
    ProductFactory(category="TOOLS").create()
    ProductFactory(category="TOOLS").create()
    ProductFactory(category="FOOD").create()

    results = Product.find_by_category("TOOLS")
    assert len(results) == 2
    assert all(p.category == "TOOLS" for p in results)


def test_find_by_availability(app):
    ProductFactory(available=True).create()
    ProductFactory(available=True).create()
    ProductFactory(available=False).create()

    results = Product.find_by_availability(True)
    assert len(results) == 2
    assert all(p.available is True for p in results)
