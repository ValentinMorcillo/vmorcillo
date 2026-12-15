from behave import then, when

from pages.multiple_windows_pages.new_window_page import NewWindowPage
from pages.multiple_windows_pages.open_new_window_page import OpenNewWindowPage


@when('I open the new window')
def step_open_new_window(context):
    open_new_window_page: OpenNewWindowPage = context.page_factory.get_page(OpenNewWindowPage)
    open_new_window_page.wait_for_page_to_load()

    context.browser.open_in_new_tab(open_new_window_page.click_here_link)


@then('the new window is opened with the text "{expected_text}"')
def step_check_new_window_text(context, expected_text):
    new_window_page: NewWindowPage = context.page_factory.get_page(NewWindowPage)
    new_window_page.wait_for_page_to_load()
    assert new_window_page.is_page_open(), "New window is not opened"

    actual_text = new_window_page.get_new_window_label_text()
    assert actual_text == expected_text, f"Expected '{expected_text}', but got '{actual_text}'"