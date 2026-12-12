from behave import then, when

from framework.utils import string_utils
from pages.dynamic_controls_page import DynamicControlPage


@when('I enable the editable field')
def step_enable_editable_field(context):
    dynamic_controls_page: DynamicControlPage = context.page_factory.get_page(DynamicControlPage)
    dynamic_controls_page.wait_for_page_to_load()
    dynamic_controls_page.click_enable_button()


@then('the editable field is available for editing')
def step_check_field_enabled(context):
    dynamic_controls_page: DynamicControlPage = context.page_factory.get_page(DynamicControlPage)
    assert dynamic_controls_page.is_page_open(), "Dynamic Controls page is not opened"
    assert dynamic_controls_page.is_input_field_enabled(), "The field is not enabled"


@when('I write a random text in the editable field')
def step_write_random_text(context):
    dynamic_controls_page: DynamicControlPage = context.page_factory.get_page(DynamicControlPage)
    context.written_text = string_utils.generate_random_string()
    dynamic_controls_page.input_text_into_input_field(context.written_text)


@then('the editable field shows the written text')
def step_check_written_text(context):
    dynamic_controls_page: DynamicControlPage = context.page_factory.get_page(DynamicControlPage)

    actual_text = dynamic_controls_page.get_value_from_input_field()
    assert actual_text == context.written_text, f"Expected '{context.written_text}', but got '{actual_text}'"