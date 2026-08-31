from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from test_data.users import VALID_USER
from playwright.sync_api import expect
from utils.logger import get_logger

logger = get_logger()

def test_inventory_loaded(inventory_page):
    inventory_page.is_loaded()
    logger.info("Inventory page loaded successfully")

def test_inventory_items_count(inventory_page):
    assert inventory_page.get_inventory_items_count() > 0
    logger.info("Inventory items count is greater than 0")

def test_sort_menu_is_visible(inventory_page):
    expect(inventory_page.product_sort_container).to_be_visible()
    logger.info("Product sort menu is visible")

def test_sort_products_low_to_high(inventory_page):
    inventory_page.sort_by("Price (low to high)")

    prices = []
    for i in range(inventory_page.get_inventory_items_count()):
        price_text = inventory_page.inventory_items.nth(i).locator(".inventory_item_price").inner_text()
        price = float(price_text.replace("$", ""))
        prices.append(price)
        print(prices)

    assert prices == sorted(prices)
    logger.info("Products sorted by price (low to high) successfully")

def test_sort_products_high_to_low(inventory_page):
    inventory_page.sort_by("Price (high to low)")

    prices = []
    for i in range(inventory_page.get_inventory_items_count()):
        price_text = inventory_page.inventory_items.nth(i).locator(".inventory_item_price").inner_text()
        price = float(price_text.replace("$", ""))
        prices.append(price)
        print(prices)

    assert prices == sorted(prices, reverse=True)
    logger.info("Products sorted by price (high to low) successfully")

def test_sort_products_a_to_z(inventory_page):
    inventory_page.sort_by("Name (A to Z)")

    names = []
    for i in range(inventory_page.get_inventory_items_count()):
        name = inventory_page.inventory_items.nth(i).locator(".inventory_item_name").inner_text()
        names.append(name)
        print(names)

    assert names == sorted(names)
    logger.info("Products sorted by name (A to Z) successfully")

def test_sort_products_z_to_a(inventory_page):
    inventory_page.sort_by("Name (Z to A)")

    names = []
    for i in range(inventory_page.get_inventory_items_count()):
        name = inventory_page.inventory_items.nth(i).locator(".inventory_item_name").inner_text()
        names.append(name)
        print(names)
    assert names == sorted(names, reverse=True)
    logger.info("Products sorted by name (Z to A) successfully")

def test_cart_icon_is_visible(inventory_page):
    expect(inventory_page.shopping_cart_link).to_be_visible()
    logger.info("Shopping cart icon is visible")

def test_add_product_to_cart(inventory_page):
    product_name = "Sauce Labs Backpack"
    inventory_page.add_product_to_cart(product_name)

    cart_count = inventory_page.get_cart_items_count()
    assert cart_count == 1
    logger.info(f"Product '{product_name}' added to cart successfully")

def test_remove_product_from_cart(inventory_page):
    product_name = "Sauce Labs Backpack"
    inventory_page.add_product_to_cart(product_name)

    cart_count = inventory_page.get_cart_items_count()
    assert cart_count == 1
    logger.info(f"Product '{product_name}' added to cart successfully")

    inventory_page.add_product_to_cart(product_name)

    cart_count_after_removal = inventory_page.get_cart_items_count()
    assert cart_count_after_removal == None
    logger.info(f"Product '{product_name}' removed from cart successfully")



