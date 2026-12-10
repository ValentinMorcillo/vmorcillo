import uuid

import pytest
from playwright.sync_api import Page, expect

from configs.settings import TEST_APP_URL

random_string = str(uuid.uuid4())


@pytest.mark.dynamic_controls
class TestDynamicControls:

    def test_dynamic_controls(self, page: Page):
        page.goto(TEST_APP_URL)

        page.get_by_role("link", name="Dynamic Controls").click()
        page.get_by_role("button", name="Enable").click()

        input_field = page.locator("#input-example input")

        expect(input_field).to_be_enabled()

        input_field.fill(random_string)

        expect(input_field).to_have_value(random_string)