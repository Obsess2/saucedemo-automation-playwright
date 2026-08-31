from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from test_data.users import LOCKED_USER, VALID_USER, INVALID_USER
from playwright.sync_api import expect
from utils.logger import get_logger

logger = get_logger()


def test_valid_login(page):
    logger.info("Starting valid login test")

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.open()
    logger.info("Login page opened")

    login.login(VALID_USER["username"], VALID_USER["password"])
    logger.info("Credentials submitted")

    assert inventory.is_loaded() is None  # expect-based validation
    logger.info("Login successful")


def test_invalid_login(page):
    logger.info("Starting invalid login test")

    login = LoginPage(page)

    login.open()
    login.login(INVALID_USER["username"], INVALID_USER["password"])

    logger.info("Invalid credentials submitted")

    error = page.locator("[data-test='error']")

    expect(error).to_be_visible()
    expect(error).to_have_text("Epic sadface: Username and password do not match any user in this service")

    logger.info("Invalid login error displayed")

def test_locked_user_login(page):
    logger.info("Starting locked user login test")

    login = LoginPage(page)

    login.open()
    login.login(LOCKED_USER["username"], LOCKED_USER["password"])

    logger.info("Locked user credentials submitted")

    error = page.locator("[data-test='error']")

    expect(error).to_be_visible()
    expect(error).to_have_text("Epic sadface: Sorry, this user has been locked out.")
    
    logger.info("Locked user login error displayed")