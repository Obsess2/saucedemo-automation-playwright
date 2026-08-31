from playwright.sync_api import expect

class BasePage:
    def __init__(self, page):
        self.page = page

    def go_to(self, url):
        self.page.goto(url)

    def click(self, locator):
        self.page.locator(locator).click()

    def fill(self, locator, text):
        self.page.locator(locator).fill(text)

    def wait_visible(self, locator):
        expect(self.page.locator(locator)).to_be_visible()

    def wait_url(self, url_part):
        expect(self.page).to_have_url(lambda url: url_part in url)