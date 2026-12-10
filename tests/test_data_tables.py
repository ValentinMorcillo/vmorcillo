import pytest
from playwright.sync_api import Page

from configs.settings import TEST_APP_URL

EXPECTED_DUE_VALUE = 251.00
CURRENCY_SYMBOL = "$"


@pytest.mark.data_tables
class TestDataTables:

    def test_data_table(self, page: Page):
        page.goto(TEST_APP_URL)

        page.get_by_role("link", name="Sortable Data Tables").click()

        due_cells = page.locator("#table2 tbody .dues")
        due_cells.first.wait_for()

        total_sum = 0.0

        rows_count = due_cells.count()
        for row_index in range(rows_count):
            due_text = due_cells.nth(row_index).inner_text()
            total_sum += float(due_text.replace(CURRENCY_SYMBOL, ""))

        assert total_sum == EXPECTED_DUE_VALUE, f"Expected Due amount: {EXPECTED_DUE_VALUE}, Actual: {total_sum}"