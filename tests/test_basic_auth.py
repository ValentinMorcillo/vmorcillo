import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.basic_auth_page import BasicAuthPage
from pages.main_page import MainPage

SUCCESS_AUTH_MSG = "Congratulations! You must have the proper credentials"


@pytest.mark.basic_auth
@pytest.mark.usefixtures("set_basic_auth")
class TestBasicAuth:

    def test_basic_auth(self, browser: Browser):
        browser.open_url(TEST_APP_URL)

        main_page = MainPage(browser.page)
        main_page.click_navigation_link("Basic Auth")

        basic_auth_page = BasicAuthPage(browser.page)
        basic_auth_page.wait_for_page_to_load()
        assert basic_auth_page.is_page_open(), "Basic Auth page is not opened"

        auth_message = basic_auth_page.get_auth_message()
        assert SUCCESS_AUTH_MSG in auth_message, f"Expected message with '{SUCCESS_AUTH_MSG}', but got '{auth_message}'"