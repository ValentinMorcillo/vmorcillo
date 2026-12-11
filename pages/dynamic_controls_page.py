from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.button import Button
from framework.ui.elements.input import Input
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class DynamicControlPage(BasePage):

    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_text("Dynamic Controls", exact=True), "Dynamic Controls Page Header")
        super().__init__(page, unique_element, "Dynamic Controls page")

        self._enable_btn = Button(page, page.get_by_role("button", name="Enable"), "Enable button")
        self._input_field = Input(page, page.get_by_role("textbox"), "Input field")

    @step("Click the Enable button")
    def click_enable_button(self) -> None:
        self._enable_btn.click()

    @step("Check if the input field is enabled")
    def is_input_field_enabled(self) -> bool:
        """Wait (up to the explicit timeout) for the field to become enabled, then report its state."""
        self._input_field.state.wait_for_enabled(no_throw=True)
        return self._input_field.state.is_enabled()

    @step("Type '{text}' into the input field")
    def input_text_into_input_field(self, text: str) -> None:
        self._input_field.type_text(text)

    @step("Get value from the input field")
    def get_value_from_input_field(self) -> str:
        return self._input_field.get_value()