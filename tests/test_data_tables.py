import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.data_tables_page import DataTablesPage
from pages.main_page import MainPage

EXPECTED_SUM = 251.0
CURRENCY_SIGN = "$"


@pytest.mark.data_tables
class TestDataTables:

    def test_sum_of_due_values_should_be_correct(self, browser: Browser):
        browser.open_url(TEST_APP_URL)

        main_page = MainPage(browser.page)
        main_page.click_navigation_link("Sortable Data Tables")

        data_tables_page = DataTablesPage(browser.page)
        data_tables_page.wait_for_page_to_load()
        assert data_tables_page.is_page_open(), "Data Tables page is not opened"

        due_values = data_tables_page.get_due_column_values()
        actual_sum = sum(float(value.replace(CURRENCY_SIGN, "")) for value in due_values)

        assert actual_sum == EXPECTED_SUM, f"Expected sum of Due values: {EXPECTED_SUM}, but got: {actual_sum}"