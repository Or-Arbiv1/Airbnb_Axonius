from playwright.sync_api import Page
import datetime


class SearchValidator:
    def __init__(self, page, city_info_locator, dates_info_locator, guests_info_locator):
        self.page = page
        self.city_info_locator = city_info_locator
        self.dates_info_locator = dates_info_locator
        self.guests_info_locator = guests_info_locator


    def validate_search_parameters(self, expected_city, expected_check_in_date, expected_check_out_date, expected_guests):
        self._wait_for_results_to_load()
        self._validate_city(expected_city)
        self._validate_dates(expected_check_in_date, expected_check_out_date)
        self._validate_guests(expected_guests)


    def _wait_for_results_to_load(self, timeout=3000):
        self.page.wait_for_timeout(timeout)


    def _validate_city(self, expected_city):
        searched_city = self.city_info_locator.inner_text()
        assert expected_city == searched_city

    def _validate_dates(self, expected_check_in_date, expected_check_out_date):
        searched_dates = self.dates_info_locator.inner_text()
        expected_dates = self._format_dates_for_airbnb(expected_check_in_date, expected_check_out_date)
        assert expected_dates == searched_dates


    def _validate_guests(self, expected_guests):
        searched_guests = self.guests_info_locator.inner_text()
        number_of_guests = int("".join(filter(str.isdigit, searched_guests)))
        assert expected_guests == number_of_guests


    def _format_dates_for_airbnb(self, check_in, check_out):
        HEBREW_MONTHS = {
            1: "בינואר",
            2: "בפברואר",
            3: "במרץ",
            4: "באפריל",
            5: "במאי",
            6: "ביוני",
            7: "ביולי",
            8: "באוגוסט",
            9: "בספטמבר",
            10: "באוקטובר",
            11: "בנובמבר",
            12: "בדצמבר",
        }

        check_in_date = datetime.datetime.strptime(check_in, "%Y-%m-%d")
        check_out_date = datetime.datetime.strptime(check_out, "%Y-%m-%d")

        if check_in_date.month == check_out_date.month:
            formatted_date = f"{check_in_date.day}–{check_out_date.day} {HEBREW_MONTHS[check_in_date.month]}"
        else:
            formatted_date = f"{check_in_date.day} {HEBREW_MONTHS[check_in_date.month]}–{check_out_date.day} {HEBREW_MONTHS[check_out_date.month]}"
        return formatted_date
