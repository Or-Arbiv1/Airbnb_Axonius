import datetime

class ReservationDetailsValidator:
    def __init__(self, page, reservation_details, apartment_title_locator, total_price_locator, dates_locator, guests_locator):
        self.page = page
        self.reservation_details = reservation_details
        self.apartment_title_locator = apartment_title_locator
        self.total_price_locator = total_price_locator
        self.dates_locator = dates_locator
        self.guests_locator = guests_locator


    def validate_reservation_details(self):
        self._validate_reservation_name()
        self._validate_guests()
        self._validate_dates()

    def _validate_reservation_name(self):
        self.apartment_title_locator.wait_for(state="visible")
        reservation_name = self.apartment_title_locator.inner_text()
        assert reservation_name.replace('\xa0', ' ') == self.reservation_details["title"].replace('\xa0', ' ')


    def _validate_dates(self):
        formatted_date = self._format_dates_for_airbnb(self.reservation_details["check-in"], self.reservation_details["check-out"])
        assert formatted_date == self.dates_locator.inner_text()


    def _validate_guests(self):
        assert self.reservation_details["guests info"].replace('\xa0', ' ') == self.guests_locator.inner_text().replace('\xa0', ' ')

    def _format_dates_for_airbnb(self, check_in, check_out):
        check_in = check_in.replace(".","-")
        check_out = check_out.replace(".","-")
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

        check_in_date = datetime.datetime.strptime(check_in, "%d-%m-%y")
        check_out_date = datetime.datetime.strptime(check_out, "%d-%m-%y")

        if check_in_date.month == check_out_date.month:
            formatted_date = f"{check_in_date.day}–{check_out_date.day} {HEBREW_MONTHS[check_in_date.month]}"
        else:
            formatted_date = f"{check_in_date.day} {HEBREW_MONTHS[check_in_date.month]}–{check_out_date.day} {HEBREW_MONTHS[check_out_date.month]}"
        return formatted_date
