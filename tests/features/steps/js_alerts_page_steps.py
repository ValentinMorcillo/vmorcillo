from behave import then, when

from pages.js_alerts_page import JavaScriptAlertsPage


@when('I accept a JavaScript alert')
def step_accept_js_alert(context):
    js_alerts_page: JavaScriptAlertsPage = context.page_factory.get_page(JavaScriptAlertsPage)
    js_alerts_page.wait_for_page_to_load()
    js_alerts_page.trigger_js_alert()


@then('the alert confirmation "{expected_message}" is displayed')
def step_check_alert_confirmation(context, expected_message):
    js_alerts_page: JavaScriptAlertsPage = context.page_factory.get_page(JavaScriptAlertsPage)
    assert js_alerts_page.is_page_open(), "JavaScript Alerts page is not opened"

    actual_message = js_alerts_page.get_result_message()
    assert actual_message == expected_message, f"Expected '{expected_message}', but got '{actual_message}'"