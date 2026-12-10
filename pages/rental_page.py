from playwright.sync_api import expect

from config import SHOP_URL


class RentalPage:
    def __init__(self, page):
        self.page = page

        # GUESS: these navigation data-test values have not been verified.
        self.categories_menu = page.locator('[data-test="nav-categories"]')
        self.rentals_link = page.locator('[data-test="nav-rentals"]')
        self.machine_cards = page.locator('[data-test^="product-"]')
        self.machine_names = self.machine_cards.locator("h5.card-title")
        self.machine_images = self.machine_cards.locator("img")
        self.machine_descriptions = self.machine_cards.locator("h5.card-title + p")
        self.machine_name = page.locator('[data-test="product-name"]')
        self.hourly_price = page.locator('[data-test="unit-price"]')

    def open(self):
        self.page.goto(SHOP_URL)
        expect(self.categories_menu).to_be_visible()
        self.categories_menu.click()
        expect(self.rentals_link).to_be_visible()
        self.rentals_link.click()

        expect(self.machine_names.first).to_be_visible()

    def open_machine(self, machine_name):
        machine_card = self.machine_cards.filter(has_text=machine_name).first
        machine_title = machine_card.locator("h5.card-title")
        expect(machine_title).to_be_visible()
        machine_title.click()
        expect(self.machine_name).to_contain_text(machine_name)
