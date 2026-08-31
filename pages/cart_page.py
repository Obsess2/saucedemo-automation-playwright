from pages.base_page import BasePage
from playwright.sync_api import expect

class CartPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.title = page.locator(".title")

    def is_loaded(self):
        expect(self.title).to_have_text("Your Cart")