import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.js_alerts_page import JavaScriptAlertsPage
from pages.main_page import MainPage


SUCCESSFUL_MESSAGE = 'You successfully clicked an alert'


@pytest.mark.alerts
class TestAlertsHandling:

    def test_successful_message_should_be_displayed_after_alert_handling(self, browser: Browser):
        browser.dialog.register_dialog_handler(browser.dialog.accept)

        browser.open_url(TEST_APP_URL)

        main_page = MainPage(browser.page)
        main_page.click_navigation_link("JavaScript Alerts")

        js_alerts_page = JavaScriptAlertsPage(browser.page)
        js_alerts_page.wait_for_page_to_load()
        assert js_alerts_page.is_page_open(), "JavaScript Alerts page is not opened"

        js_alerts_page.click_for_js_alert_button()

        result_text = js_alerts_page.get_result_text()
        assert result_text == SUCCESSFUL_MESSAGE, f"Expected '{SUCCESSFUL_MESSAGE}', but got '{result_text}'"