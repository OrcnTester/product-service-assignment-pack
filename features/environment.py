"""Behave environment hooks."""

import os


def before_all(context):
    context.base_url = os.getenv("BDD_BASE_URL", "http://localhost:5000")
    context.web_url = os.getenv("BDD_WEB_URL", "http://localhost:5000/")
