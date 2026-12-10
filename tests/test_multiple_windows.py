import pytest
from playwright.sync_api import Page, expect

from configs.settings import TEST_APP_URL

NEW_WINDOW_TEXT = "New Window"


@pytest.mark.multiple_windows
class TestMultipleWindows:

    def test_new_window_text_is_displayed(self, page: Page):
        page.goto(TEST_APP_URL)

        page.get_by_role("link", name="Multiple Windows").click()

        click_here_link = page.get_by_role("link", name="Click Here")

        with page.expect_popup() as new_window_info:
            click_here_link.click()
        new_window = new_window_info.value

        expect(new_window.get_by_role("heading", name=NEW_WINDOW_TEXT)).to_be_visible()