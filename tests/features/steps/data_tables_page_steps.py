from behave import then

from pages.data_tables_page import DataTablesPage


@then('the total of all dues in the Example 1 table is {expected_total:f}')
def step_check_total_due(context, expected_total):
    data_tables_page: DataTablesPage = context.page_factory.get_page(DataTablesPage)
    data_tables_page.wait_for_page_to_load()
    assert data_tables_page.is_page_open(), "Data Tables page is not opened"

    table_content = data_tables_page.get_table1_content()
    actual_total = data_tables_page.get_total_due_value(table_content)
    assert actual_total == expected_total, f"Expected total due: {expected_total}, but got: {actual_total}"