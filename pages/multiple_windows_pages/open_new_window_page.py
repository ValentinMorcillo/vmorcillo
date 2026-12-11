from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.button import Button
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage


class OpenNewWindowPage(BasePage):

    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_role("heading", name="Opening a new window"),
                               "Opening a new window page header")
        super().__init__(page, unique_element, "Open New Window Page")

        self._click_here_link = Button(page, page.get_by_role("link", name="Click Here"), "Click Here link")

    @step("Click 'Click Here' link and switch to the opened window")
    def click_here_link_and_switch_to_new_window(self) -> Page:
        return self.click_and_switch_to_new_tab(self._click_here_link)