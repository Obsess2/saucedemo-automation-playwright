from pages.base_page import BasePage
from playwright.sync_api import expect

class LoginPage(BasePage):

    URL = "https://www.saucedemo.com"

    def __init__(self, page):
        super().__init__(page)

        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.login_btn = page.locator("#login-button")

    def open(self):
        self.go_to(self.URL)
        self.wait_visible("#login-button")  # page fully loaded

    def login(self, user, pwd):
        self.username.fill(user)
        self.password.fill(pwd)
        self.login_btn.click()