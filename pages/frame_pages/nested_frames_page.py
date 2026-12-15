from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class NestedFramesPage(BasePage):
    def __init__(self, page: Page):
        unique_element = Label(page, page.locator('frame[name="frame-top"]'), "unique element of Nested Frames Page")
        super().__init__(page, unique_element, 'Nested Frames Page')

        top_frame = page.frame_locator('frame[name="frame-top"]')
        self._left_frame_label = Label(
            page,
            top_frame.frame_locator('frame[name="frame-left"]').locator('body'),
            'Left Frame label'
        )
        self._right_frame_label = Label(
            page,
            top_frame.frame_locator('frame[name="frame-right"]').locator('body'),
            'Right Frame label'
        )

    @step("Get text of the left frame")
    def get_left_frame_text(self) -> str:
        self._left_frame_label.state.wait_for_displayed()
        return self._left_frame_label.get_text()

    @step("Get text of the right frame")
    def get_right_frame_text(self) -> str:
        self._right_frame_label.state.wait_for_displayed()
        return self._right_frame_label.get_text()