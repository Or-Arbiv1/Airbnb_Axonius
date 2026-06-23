# Airbnb E2E Automation

End-to-end UI test automation for the Airbnb web platform, built with **Playwright** and **Pytest** using the **Page Object Model (POM)** pattern.

> Originally built as an Automation Developer interview task. It exercises a real-world flow — search, result validation, data analysis, and a reservation simulation — against Airbnb's Hebrew site (`he.airbnb.com`).

## What it does

- **Search** – fills the Airbnb search form (city, check-in/check-out dates, adults and children) and submits it.
- **Validation** – confirms the results page reflects the exact search parameters (city, dates, guest count).
- **Analysis** – collects every listing card across the results, then identifies the **highest-rated** and **cheapest** options, and logs a summary to file.
- **Reservation simulation** – drills into a selected listing, validates its details (title, dates, guests, total price) against the search criteria, and walks the booking flow.

## Tech stack

| Concern | Choice |
| --- | --- |
| Browser automation | Playwright (sync API, Chromium) |
| Test runner | Pytest |
| Design pattern | Page Object Model |

## Project structure

```
pages/      Page Object Models — Search, Results, Details, Reservation
helpers/    Validators, result analysis, and logging
tests/      Test cases
conftest.py Pytest fixtures (browser / page lifecycle)
pytest.ini  Pytest configuration
```

## Getting started

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Install Playwright browsers
playwright install

# 3. Run the tests (-s shows print output)
pytest -s
```

The browser launches in headed mode by default (see `conftest.py`) so you can watch the flow run.

## Notes

- Selectors target Airbnb's live site, so UI changes upstream may require locator updates.
- Tests run against the Hebrew locale (`he.airbnb.com`); the search/validation text is in Hebrew.
