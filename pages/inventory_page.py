from pages.base_page import BasePage
from playwright.sync_api import expect

class InventoryPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.title = page.locator(".title")  # "Products"

        self.inventory_container = page.locator("[data-test='inventory-container']")
        self.inventory_items = page.locator("[data-test='inventory-item']")

        self.shopping_cart_container = page.locator("[id='shopping-cart-container']")
        self.shopping_cart_link = page.locator("[data-test='shopping-cart-link']")
        self.shopping_cart_badge = page.locator("[data-test='shopping-cart-badge']")

        self.product_sort_container = page.locator("[data-test='product-sort-container']")

    def is_loaded(self):
        expect(self.title).to_have_text("Products")
        expect(self.inventory_container).to_be_visible()

    def get_inventory_items_count(self):
        return self.inventory_items.count()
    
    def add_product_to_cart(self, product_name):
        self.page.locator(f"xpath=//div[text()='{product_name}']/ancestor::div[@data-test='inventory-item']//button").click()

    def open_cart(self):
        self.shopping_cart_link.click()

    def get_cart_items_count(self):
        if self.shopping_cart_badge.count() > 0:
            return int(self.shopping_cart_badge.inner_text())
        
    def sort_by(self, option):
        self.product_sort_container.select_option(option)
