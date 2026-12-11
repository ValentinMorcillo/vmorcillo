import pytest
from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.main_page import MainPage
from pages.frame_pages.frames_page import FramesPage
from pages.frame_pages.nested_frames_page import NestedFramesPage

LEFT_FRAME_TEXT = 'LEFT'
RIGHT_FRAME_TEXT = 'RIGHT'

class TestNestedFrames:

    @pytest.mark.frames
    def test_interact_with_text_in_nested_frame(self, browser: Browser):
        browser.open_url(TEST_APP_URL)

        main_page = MainPage(browser.page)
        main_page.click_navigation_link('Frames')

        frames_page = FramesPage(browser.page)
        frames_page.click_nested_frames_button()

        nested_frames_page = NestedFramesPage(browser.page)
        nested_frames_page.wait_for_page_to_load()
        assert nested_frames_page.is_page_open(), "Nested Frames page is not opened"

        left_frame_text = nested_frames_page.get_left_frame_text()
        assert left_frame_text == LEFT_FRAME_TEXT, f"Expected '{LEFT_FRAME_TEXT}', but got '{left_frame_text}'"

        right_frame_text = nested_frames_page.get_right_frame_text()
        assert right_frame_text == RIGHT_FRAME_TEXT, f"Expected '{RIGHT_FRAME_TEXT}', but got '{right_frame_text}'"