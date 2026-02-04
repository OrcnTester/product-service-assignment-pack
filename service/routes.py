"""Service routes for Product resource."""

from __future__ import annotations

from flask import Blueprint, jsonify, request, abort, current_app, render_template
from werkzeug.exceptions import UnsupportedMediaType

from service.common.status import (
    HTTP_200_OK,
    HTTP_201_CREATED,
    HTTP_204_NO_CONTENT,
    HTTP_400_BAD_REQUEST,
    HTTP_404_NOT_FOUND,
    HTTP_415_UNSUPPORTED_MEDIA_TYPE,
)
from service.models import Product, DataValidationError, db

bp = Blueprint("routes", __name__)


def _require_json():
    if request.content_type and "application/json" not in request.content_type:
        abort(HTTP_415_UNSUPPORTED_MEDIA_TYPE, "Content-Type must be application/json")


@bp.route("/", methods=["GET"])
def index():
    """Home page for the service (simple UI used by BDD web steps)."""
    return render_template("index.html")


@bp.route("/health", methods=["GET"])
def health():
    return jsonify(status="OK"), HTTP_200_OK


# -------------------- Product CRUD --------------------

@bp.route("/products", methods=["POST"])
def create_products():
    """Creates a Product"""
    _require_json()
    product = Product()
    try:
        product.deserialize(request.get_json())
        product.create()
    except DataValidationError as err:
        abort(HTTP_400_BAD_REQUEST, str(err))

    return jsonify(product.serialize()), HTTP_201_CREATED


@bp.route("/products/<int:product_id>", methods=["GET"])
def read_products(product_id: int):
    """Reads a Product"""
    product = Product.find(product_id)
    if not product:
        abort(HTTP_404_NOT_FOUND, "Product not found")

    return jsonify(product.serialize()), HTTP_200_OK


@bp.route("/products/<int:product_id>", methods=["PUT"])
def update_products(product_id: int):
    """Updates a Product"""
    _require_json()
    product = Product.find(product_id)
    if not product:
        abort(HTTP_404_NOT_FOUND, "Product not found")

    try:
        product.deserialize(request.get_json())
        product.id = product_id
        product.update()
    except DataValidationError as err:
        abort(HTTP_400_BAD_REQUEST, str(err))

    return jsonify(product.serialize()), HTTP_200_OK


@bp.route("/products/<int:product_id>", methods=["DELETE"])
def delete_products(product_id: int):
    """Deletes a Product"""
    product = Product.find(product_id)
    if not product:
        abort(HTTP_404_NOT_FOUND, "Product not found")

    product.delete()
    return "", HTTP_204_NO_CONTENT


@bp.route("/products", methods=["GET"])
def list_products():
    """Lists all Products and supports filtering by name/category/availability."""
    name = request.args.get("name")
    category = request.args.get("category")
    available = request.args.get("available")

    if name:
        products = Product.find_by_name(name)
    elif category:
        products = Product.find_by_category(category)
    elif available is not None:
        available_bool = str(available).lower() in ("true", "1", "yes", "y")
        products = Product.find_by_availability(available_bool)
    else:
        products = Product.all()

    results = [p.serialize() for p in products]
    return jsonify(results), HTTP_200_OK
