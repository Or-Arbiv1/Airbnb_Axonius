from playwright.sync_api import Page
from helpers.loger import Loger

class DetailsPage:
    def __init__(self, page:Page):
        self.page = page
        self.all_text = page.locator('div[data-testid="book-it-default"]')
        self.price_per_night = page.locator('div[data-testid="book-it-default"]').locator("span").nth(1)
        self.check_in_data = page.locator('div[data-testid="change-dates-checkIn"]')
        self.check_out_data = page.locator('div[data-testid="change-dates-checkOut"]')
        self.guests_info =page.locator("#GuestPicker-book_it-trigger").locator("span")
        self.popup_close_button = page.locator('button[aria-label="סגירה"]')
        self.total_price = page.locator('div:has-text("סך הכול")').locator("span._j1kt73").nth(1)
        self.book_button = page.locator('button[data-testid="homes-pdp-cta-btn"]').nth(1)
        self.apartment_title = page.locator('div[data-plugin-in-point-id="TITLE_DEFAULT"] h1')
        self.loger = Loger()



    def print_details(self):
        self._wait_for_results_to_load()
        try:
            self.popup_close_button.click()
        except:
            pass

        data = {
            "title":self.apartment_title.inner_text(),
            "check-in": self.check_in_data.inner_text(),
            "check-out": self.check_out_data.inner_text(),
            "price per night": self.price_per_night.inner_text(),
            "guests info": self.guests_info.inner_text(),
            "total": self.total_price.inner_text()
        }

        print(data)

        log_entries = [f"{key}: {value}" for key, value in data.items()]
        self.loger.log_to_file(file_name="Case_2_summary",data=log_entries)

        self.book_button.click()
        self._wait_for_results_to_load()
        return data

    def _wait_for_results_to_load(self, timeout=3000):
        self.page.wait_for_timeout(timeout)
