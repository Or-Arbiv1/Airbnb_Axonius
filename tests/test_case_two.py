from datetime import date, timedelta

from pages.details_page import DetailsPage
from pages.results_page import ResultsPage
from pages.search_page import SearchPage
from pages.reservation_page import ReservationPage


def test_case_two(page):
    url = "https://he.airbnb.com/"
    city = "תל אביב"
    check_in = (date.today() + timedelta(days=21)).strftime("%Y-%m-%d")
    check_out = (date.today() + timedelta(days=22)).strftime("%Y-%m-%d")
    adults = 2
    children = 1

    search_page = SearchPage(page)
    search_page.run_search(url, city, check_in, check_out, adults, children)

    results_page = ResultsPage(page)
    results_page.validate_search_parameters(expected_city=city, expected_check_in_date=check_in, expected_check_out_date=check_out, expected_guests=adults+children)

    new_page = results_page.analyze_results_for_case_two()
    details_page = DetailsPage(new_page)
    reservation_details = details_page.print_details()
    reservation_page = ReservationPage(new_page,reservation_details)

    # reservation_page.validate_details()

    reservation_page.enter_phone_number()

