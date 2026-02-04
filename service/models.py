"""Product model and persistence helpers."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Boolean, Column, Float, Integer, String
from sqlalchemy.exc import IntegrityError


db = SQLAlchemy()


class DataValidationError(ValueError):
    """Used for an data validation errors when deserializing."""


class Product(db.Model):
    """Represents a Product in the catalog."""

    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String(63), nullable=False, index=True)
    description = Column(String(255), nullable=True)
    price = Column(Float, nullable=False, default=0.0)
    available = Column(Boolean(), nullable=False, default=True, index=True)
    category = Column(String(63), nullable=False, index=True)

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Product {self.name} id=[{self.id}]>"

    def create(self) -> "Product":
        """Creates a Product in the database."""
        db.session.add(self)
        db.session.commit()
        return self

    def update(self) -> "Product":
        """Updates a Product in the database."""
        if self.id is None:
            raise DataValidationError("Update called with no id")
        db.session.commit()
        return self

    def delete(self) -> None:
        """Removes a Product from the database."""
        db.session.delete(self)
        db.session.commit()

    def serialize(self) -> dict:
        """Serializes a Product into a dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "price": self.price,
            "available": self.available,
            "category": self.category,
        }

    def deserialize(self, data: dict) -> "Product":
        """Deserializes a Product from a dictionary."""
        if not isinstance(data, dict):
            raise DataValidationError("Invalid product: body is not a dictionary")

        try:
            self.name = data["name"]
            self.description = data.get("description")
            self.price = float(data.get("price", 0.0))
            self.available = bool(data.get("available", True))
            self.category = data["category"]
        except KeyError as err:
            raise DataValidationError(f"Missing required field: {err.args[0]}") from err
        except (TypeError, ValueError) as err:
            raise DataValidationError("Invalid field type") from err

        return self

    # ---- class methods ----
    @classmethod
    def init_db(cls, app) -> None:
        """Initializes the database."""
        db.init_app(app)
        with app.app_context():
            db.create_all()

    @classmethod
    def all(cls) -> List["Product"]:
        return cls.query.all()

    @classmethod
    def find(cls, product_id: int) -> Optional["Product"]:
        return cls.query.get(product_id)

    @classmethod
    def find_by_name(cls, name: str) -> List["Product"]:
        return cls.query.filter(cls.name == name).all()

    @classmethod
    def find_by_category(cls, category: str) -> List["Product"]:
        return cls.query.filter(cls.category == category).all()

    @classmethod
    def find_by_availability(cls, available: bool = True) -> List["Product"]:
        return cls.query.filter(cls.available == available).all()
