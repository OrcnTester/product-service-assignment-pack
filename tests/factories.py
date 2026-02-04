"""Factories to generate test data."""

import random
import factory
from faker import Faker

from service.models import Product, db

fake = Faker()


CATEGORIES = ["TOOLS", "CLOTHING", "FOOD", "ELECTRONICS"]


class ProductFactory(factory.Factory):
    """Creates fake Products"""

    class Meta:
        model = Product

    id = factory.Sequence(lambda n: n)
    name = factory.LazyFunction(lambda: fake.unique.word().title())
    description = factory.LazyFunction(lambda: fake.sentence(nb_words=6))
    price = factory.LazyFunction(lambda: round(random.uniform(1.0, 999.0), 2))
    available = factory.LazyFunction(lambda: random.choice([True, False]))
    category = factory.LazyFunction(lambda: random.choice(CATEGORIES))
