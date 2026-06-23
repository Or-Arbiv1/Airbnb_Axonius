import re
from playwright.sync_api import Page,Locator

class ResultsAnalyzer:
    def __init__(self, page:Page , result_cards_locator,next_page_button_locator, previous_page_button_locator ):
        self.page = page
        self.result_cards_locator = result_cards_locator
        self.next_page_button_locator = next_page_button_locator
        self.previous_page_button_locator = previous_page_button_locator
        self.all_results = []
        self.highest_rated_results = []
        self.cheapest_results = []




    def collect_all_results(self):
        not_last_page_flag = True
        while not_last_page_flag:
            self._wait_for_results_to_load()
            results_count = self.result_cards_locator.count()
            for i in range(results_count):
                item_info = self.result_cards_locator.nth(i)
                apartment_info = self._parse_listing_text(item_info.inner_text())
                if all(apartment_info.values()):
                    self.all_results.append(apartment_info)
            if self.next_page_button_locator.is_visible():
                self.next_page_button_locator.click()
            else:
                not_last_page_flag = False

    def new_collect_all_results(self):
        not_last_page_flag = True
        while not_last_page_flag:
            self._wait_for_results_to_load_new()
            results_count = self.result_cards_locator.count()
            for i in range(results_count):
                item_info = self.result_cards_locator.nth(i)
                # print(item_info)
                apartment_info = self._parse_listing_text(item_info.inner_text())
                if all(apartment_info.values()):
                    self._update_cheapest_results(apartment_info)
                    self._update_highest_rated_results(apartment_info)

            if self.next_page_button_locator.is_visible():
                self.next_page_button_locator.click()
            else:
                not_last_page_flag = False
        return [self.highest_rated_results, self.cheapest_results]

    def _update_cheapest_results(self, apartment_info):
        if len(self.cheapest_results) == 0:
            self.cheapest_results.append(apartment_info)
        elif self.cheapest_results[0]["price"] == apartment_info["price"]:
            self.cheapest_results.append(apartment_info)
        elif self.cheapest_results[0]["price"] > apartment_info["price"]:
            self.cheapest_results.clear()
            self.cheapest_results.append(apartment_info)

    def _update_highest_rated_results(self, apartment_info):
        if len(self.highest_rated_results) == 0:
            self.highest_rated_results.append(apartment_info)
        elif self.highest_rated_results[0]["rating"] == apartment_info["rating"]:
            self.highest_rated_results.append(apartment_info)
        elif self.highest_rated_results[0]["rating"] < apartment_info["rating"]:
            self.highest_rated_results.clear()
            self.highest_rated_results.append(apartment_info)

    def _wait_for_results_to_load_new(self):
        self.result_cards_locator.first.wait_for(state="visible")
        self.result_cards_locator.last.wait_for(state="visible")

    def find_highset_rated_locator(self):
        highest_rated_info = self.find_highest_rated_result()
        self._return_to_first_page()
        result_card_locator = self._find_locator(highest_rated_info)
        result_card_locator_info = self._parse_listing_text(result_card_locator.inner_text())
        assert result_card_locator_info == highest_rated_info
        return result_card_locator



    def find_highest_rated_result(self):
        if not self.all_results:
            return None
        highest_rated_result_information = self.all_results[0]
        for result in self.all_results:
            if result["rating"] > highest_rated_result_information["rating"]:
                highest_rated_result_information = result
        return highest_rated_result_information

    def find_cheapest_result(self):
        if not self.all_results:
            return None
        cheapest_result_information = self.all_results[0]
        for result in self.all_results:
            if result["price"] < cheapest_result_information["price"]:
                cheapest_result_information = result
        return cheapest_result_information

    def _find_locator(self, apartment_info):
        not_last_page_flag = True
        while not_last_page_flag:
            self._wait_for_results_to_load()
            results_count = self.result_cards_locator.count()
            for i in range(results_count):
                item_locator = self.result_cards_locator.nth(i)
                if self._parse_listing_text(item_locator.inner_text()) == apartment_info:
                    return item_locator
            if self.next_page_button_locator.is_visible():
                self.next_page_button_locator.click()
            else:
                not_last_page_flag = False
        return None

    def _return_to_first_page(self):
        while self.previous_page_button_locator.is_visible():
            self.previous_page_button_locator.click()
        self._wait_for_results_to_load()


    def _find_highest_rated_result_index(self, highest_rated_result_info):
        if highest_rated_result_info in self.all_results:
            return self.all_results.index(highest_rated_result_info)
        return None

    def _wait_for_results_to_load(self, timeout=3000):
        self.page.wait_for_timeout(timeout)

    def _parse_listing_text(self, text):
        lines = [line.strip() for line in text.splitlines() if line.strip()]

        title = ""
        name = ""
        price = None
        rating = None

        # Title will often be the first match after the property type
        property_type_pattern = r"^(דירה|בית|אכסניה|חדר במלון|לופט|מלון בוטיק).*"
        for i, line in enumerate(lines):
            if re.match(property_type_pattern, line):
                title = line
                if i + 1 < len(lines):
                    name = lines[i + 1]
                break

        # Price: pick the last "סה\"כ ₪" match
        price_matches = re.findall(r"סה\"כ ₪([\d,]+)", text)
        if price_matches:
            price = float(price_matches[-1].replace(",", ""))

        # Rating: match "X.XX (Y)" or "דירוג ממוצע של X.XX מתוך 5"
        rating_match = re.search(r"(\d\.\d{1,2}) \(\d+\)", text)
        if rating_match:
            rating = float(rating_match.group(1))
        else:
            alt_rating_match = re.search(r"דירוג ממוצע של (\d\.\d{1,2}) מתוך 5", text)
            if alt_rating_match:
                rating = float(alt_rating_match.group(1))
            else:
                rating = -1

        return {
            "title": title,
            "name": name,
            "price": price,
            "rating": rating
        }