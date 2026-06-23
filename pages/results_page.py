from playwright.sync_api import Page
from helpers.results_analyzer import ResultsAnalyzer
from helpers.search_validator import SearchValidator
from helpers.loger import Loger

class ResultsPage:
    def __init__(self, page:Page):
        self.page = page
        self.city_info = page.locator('button[data-testid="little-search-location"]').locator("div")
        self.dates_info = page.locator('button[data-testid="little-search-anytime"]').locator("div")
        self.guests_info = page.locator('button[data-testid="little-search-guests"]').locator("div").nth(0)
        self.result_cards_info = page.locator('div[itemprop="itemListElement"][itemscope][itemtype="http://schema.org/ListItem"]')
        self.next_page_button = page.locator('a[aria-label="הבא"]')
        self.previous_page_button = page.locator('a[aria-label="בעבר"]')

        self.validator = SearchValidator(page = page, city_info_locator=self.city_info, dates_info_locator=self.dates_info, guests_info_locator=self.guests_info)
        self.analyzer = ResultsAnalyzer(page = page, result_cards_locator=self.result_cards_info, next_page_button_locator=self.next_page_button, previous_page_button_locator=self.previous_page_button)
        self.loger = Loger()

    def validate_search_parameters(self, expected_city, expected_check_in_date, expected_check_out_date, expected_guests):
        self.validator.validate_search_parameters(expected_city, expected_check_in_date, expected_check_out_date, expected_guests)

    def analyze_results(self):
        self.analyzer.collect_all_results()
        highest_rated = self.analyzer.find_highest_rated_result()
        cheapest_result = self.analyzer.find_cheapest_result()
        self.loger.log_to_file("Case_1_summary", [highest_rated, cheapest_result])

    def new_analyze_results(self):
        [highest_rated, cheapest_result] = self.analyzer.new_collect_all_results()
        print(f"Highest rated: {highest_rated}")
        print(f"Cheapest result: {cheapest_result}")
        self.loger.log_to_file("New_case_1_summary", [highest_rated, cheapest_result])


    def analyze_results_for_case_two(self):
        self.analyzer.collect_all_results()
        highest_rated_locator = self.analyzer.find_highset_rated_locator()
        with self.page.context.expect_page() as new_tab_info:
            highest_rated_locator.click(force=True)

        new_tab = new_tab_info.value
        new_tab.wait_for_load_state()
        return new_tab


