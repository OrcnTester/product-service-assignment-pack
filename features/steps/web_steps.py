"""Web and API step definitions used by behave.

This file includes:
- Button click step definition (Selenium)
- Verifying text present / not present (Selenium)
- Verifying a specific message is present (Selenium)
- API-driven steps used by products.feature (requests)

Note: Selenium steps require a working Chrome/Chromedriver on your machine.
"""

import json
import time
import requests
from behave import when, then, given
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# -------------------- Selenium (UI) helpers --------------------

def _get_browser(context):
    if getattr(context, "browser", None):
        return context.browser

    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    context.browser = webdriver.Chrome(options=options)
    context.browser.set_window_size(1280, 900)
    return context.browser


@given("I am on the home page")
def step_open_home(context):
    browser = _get_browser(context)
    browser.get(context.web_url)


@when('I click the "{button_text}" button')
def step_click_button(context, button_text):
    """Button click step definition."""
    browser = _get_browser(context)
    # map user-friendly button text to ids (keeps tests stable)
    mapping = {
        "List All": "btn_list_all",
        "Clear": "btn_clear",
        "Search": "btn_search",
    }
    btn_id = mapping.get(button_text, None)

    if btn_id:
        elem = WebDriverWait(browser, 10).until(EC.element_to_be_clickable((By.ID, btn_id)))
        elem.click()
    else:
        # fallback: find button by visible text
        elem = WebDriverWait(browser, 10).until(EC.element_to_be_clickable((By.XPATH, f"//button[normalize-space()='{button_text}']")))
        elem.click()


@then('I should see "{text}" in the page')
def step_see_text(context, text):
    """Verify a specific name or text is present."""
    browser = _get_browser(context)
    WebDriverWait(browser, 10).until(lambda d: text in d.page_source)


@then('I should not see "{text}" in the page')
def step_not_see_text(context, text):
    """Verify a specific name or text is NOT present."""
    browser = _get_browser(context)
    # allow UI to settle
    time.sleep(0.4)
    assert text not in browser.page_source


@then('I should see the message "{message}"')
def step_see_message(context, message):
    """Verify a specific message is present."""
    browser = _get_browser(context)
    flash = WebDriverWait(browser, 10).until(EC.presence_of_element_located((By.ID, "flash_message")))
    WebDriverWait(browser, 10).until(lambda d: message in flash.text)


# -------------------- API (products.feature) steps --------------------

@when("I list all products")
def step_list_all(context):
    context.resp = requests.get(f"{context.base_url}/products", timeout=10)
    context.results = context.resp.json() if context.resp.ok else []


@when('I request a product by name "{name}"')
def step_request_by_name(context, name):
    context.resp = requests.get(f"{context.base_url}/products", params={"name": name}, timeout=10)
    context.results = context.resp.json() if context.resp.ok else []
    context.product = context.results[0] if context.results else None


@when('I search for products by name "{name}"')
def step_search_by_name(context, name):
    context.execute_steps(f'''
        When I request a product by name "{name}"
    ''')


@when('I search for products in category "{category}"')
def step_search_by_category(context, category):
    context.resp = requests.get(f"{context.base_url}/products", params={"category": category}, timeout=10)
    context.results = context.resp.json() if context.resp.ok else []


@when('I search for products with availability "{available}"')
def step_search_by_availability(context, available):
    context.resp = requests.get(f"{context.base_url}/products", params={"available": available}, timeout=10)
    context.results = context.resp.json() if context.resp.ok else []


@when("I update the product to be available")
def step_update_available(context):
    assert context.product is not None, "No product loaded to update"
    payload = dict(context.product)
    payload["available"] = True
    pid = payload["id"]
    context.resp = requests.put(f"{context.base_url}/products/{pid}", json=payload, timeout=10)
    context.product = context.resp.json() if context.resp.ok else None


@when("I delete the product")
def step_delete_product(context):
    assert context.product is not None, "No product loaded to delete"
    pid = context.product["id"]
    context.resp = requests.delete(f"{context.base_url}/products/{pid}", timeout=10)
    # refresh list to validate deletion in subsequent steps
    context.results = requests.get(f"{context.base_url}/products", timeout=10).json()


@then("I should receive a successful response")
def step_success(context):
    assert context.resp is not None
    assert context.resp.status_code in (200, 201, 204), context.resp.text


@then('I should see "{text}" in the results')
def step_see_in_results(context, text):
    hay = json.dumps(context.results)
    assert text in hay


@then('I should not see "{text}" in the results')
def step_not_see_in_results(context, text):
    hay = json.dumps(context.results)
    assert text not in hay


@then('I should see "true" in the product details')
def step_true_in_details(context):
    assert context.product is not None
    assert context.product.get("available") is True
