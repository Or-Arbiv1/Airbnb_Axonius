from datetime import date, timedelta

from pages.results_page import ResultsPage
from pages.search_page import SearchPage

def test_case_one(page):
    url = "https://he.airbnb.com/"
    city = "תל אביב"
    check_in = (date.today() + timedelta(days=14)).strftime("%Y-%m-%d")
    check_out = (date.today() + timedelta(days=15)).strftime("%Y-%m-%d")
    adults = 2
    children = 0

    search_page = SearchPage(page)
    search_page.run_search(url, city, check_in, check_out, adults, children)

    results_page = ResultsPage(page)
    results_page.validate_search_parameters(expected_city=city, expected_check_in_date=check_in, expected_check_out_date=check_out, expected_guests=adults+children)
    results_page.new_analyze_results()
