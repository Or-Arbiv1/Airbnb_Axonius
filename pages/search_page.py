from playwright.sync_api import Page

class SearchPage:
    def __init__(self, page: Page):
        self.page = page
        self.search_input = page.locator("#bigsearch-query-location-input")
        self.date_picker = page.locator("div", has_text="צ'ק-אין").locator("text=הוספת תאריכים").nth(0)
        self.date_panel = page.locator('[data-testid= "structured-search-input-field-dates-panel"]')
        self.check_in_date = lambda date: page.locator(f'button[data-state--date-string="{date}"]')
        self.check_out_date = lambda date: page.locator(f'button[data-state--date-string="{date}"]')
        self.guests_button = page.locator("div", has_text="מי").locator("text=הוספת אורחים").nth(1)
        self.guests_panel = page.locator('[data-testid= "structured-search-input-field-guests-panel"]')
        self.add_adult_button = page.locator('button[data-testid="stepper-adults-increase-button"]')
        self.add_child_button = page.locator('button[data-testid="stepper-children-increase-button"]')
        self.search_button = page.locator('button[data-testid="structured-search-input-search-button"]')


    def run_search(self,url, city, check_in, check_out, adults, children):
        self.goto(url)
        self.fill_search_form(city, check_in, check_out, adults, children)
        self.click_search_button()


    def goto(self, url):
        self.page.goto(url)


    def fill_search_form(self, city, check_in_date, check_out_date, number_of_adults, number_of_children):
        self.search_input.fill(f"{city}")
        self.date_picker.click()
        self.date_panel.wait_for()
        self.check_in_date(check_in_date).click()
        self.check_out_date(check_out_date).click()
        self.set_guests(number_of_adults, number_of_children)


    def set_guests(self, adults, children):
        self.guests_button.click()
        self.guests_panel.wait_for()
        for _ in range(adults):
            self.add_adult_button.click()
        for _ in range(children):
            self.add_child_button.click()


    def click_search_button(self):
        self.search_button.click()