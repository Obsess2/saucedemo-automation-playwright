from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from test_data.users import VALID_USER
from playwright.sync_api import expect
from utils.logger import get_logger

logger = get_logger()

def test_cart_page_loaded(cart_page):
    cart_page.is_loaded()
    logger.info("Cart page loaded successfully")