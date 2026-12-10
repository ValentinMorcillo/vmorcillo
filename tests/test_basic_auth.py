import pytest
from playwright.sync_api import Page, expect

from configs.settings import TEST_APP_URL

AUTH_USERNAME = "admin"
AUTH_PASSWORD = "admin"
SUCCESS_AUTH_MSG = "Congratulations! You must have the proper credentials."


@pytest.mark.basic_auth
class TestBasicAuth:

    def test_basic_auth(self, page: Page):
        auth_context = page.context.browser.new_context(
            http_credentials={"username": AUTH_USERNAME, "password": AUTH_PASSWORD}
        )
        auth_page = auth_context.new_page()

        auth_page.goto(TEST_APP_URL)
        auth_page.get_by_role("link", name="Basic Auth").click()

        expect(auth_page.get_by_text(SUCCESS_AUTH_MSG)).to_be_visible()
        auth_context.close()