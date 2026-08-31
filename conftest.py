import pytest
import os
from playwright.sync_api import sync_playwright

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from test_data.users import VALID_USER


@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        yield page

        context.close()
        browser.close()

@pytest.fixture
def inventory_page(page):

    login = LoginPage(page)

    login.open()
    login.login(
        VALID_USER["username"],
        VALID_USER["password"]
    )

    inventory = InventoryPage(page)
    inventory.is_loaded()

    return inventory

@pytest.fixture
def cart_page(page):

    login = LoginPage(page)

    login.open()
    login.login(
        VALID_USER["username"],
        VALID_USER["password"]
    )

    inventory = InventoryPage(page)
    inventory.is_loaded()
    inventory.open_cart()

    return page

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page", None)

        if page:
            os.makedirs("screenshots", exist_ok=True)
            page.screenshot(
                path=f"screenshots/{item.name}.png",
                full_page=True
            )