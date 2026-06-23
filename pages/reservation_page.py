from playwright.sync_api import Page
from helpers.reservation_details_validator import ReservationDetailsValidator

class ReservationPage:
    def __init__(self, page: Page,reservation_details):
        self.page = page
        self.reservation_details = reservation_details
        self.dates_info = page.locator('div[data-plugin-in-point-id="DATE_PICKER"]').locator('div.s1q42845')
        self.guests_info = page.locator('div[data-plugin-in-point-id="GUEST_PICKER"]').locator('div.s1q42845')
        self.total_price_info = page.locator('div[data-testid="price-item-total"]').locator("span").nth(0)
        self.apartment_title =  page.locator('div#LISTING_CARD-title')
        self.phone_numer_input = page.locator('input[data-testid="login-signup-phonenumber"]')
        self.validator = ReservationDetailsValidator(page= page, reservation_details= self.reservation_details, dates_locator= self.dates_info, guests_locator= self.guests_info, total_price_locator= self.total_price_info, apartment_title_locator= self.apartment_title)

    def validate_details(self):
        self._wait_for_results_to_load(10000)
        print(self.apartment_title.inner_text())
        print(self.total_price_info.inner_text())
        print(self.dates_info.inner_text())
        print(self.guests_info.inner_text())
        self.validator.validate_reservation_details()


    def enter_phone_number(self):
        if self.phone_numer_input.is_visible():
            # Placeholder number — replace with a test account number if needed.
            self.phone_numer_input.fill("500000000")
        self._wait_for_results_to_load()

    def _wait_for_results_to_load(self, timeout=3000):
        self.page.wait_for_timeout(timeout)
