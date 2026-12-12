from behave import then

from pages.basic_auth_page import BasicAuthPage


@then('access is granted with the message "{expected_message}"')
def step_check_access_granted(context, expected_message):
    basic_auth_page: BasicAuthPage = context.page_factory.get_page(BasicAuthPage)
    basic_auth_page.wait_for_page_to_load()
    assert basic_auth_page.is_page_open(), "Basic Auth page is not opened"

    actual_message = basic_auth_page.get_auth_message()
    assert expected_message in actual_message, f"Expected message with '{expected_message}', but got '{actual_message}'"