@alerts
Feature: Alerts handling
  As a user, I want to confirm JavaScript alerts, so that the page knows I acknowledged them

  @fixture.register_dialog_handler
  Scenario: Accepting a JavaScript alert
    Given the main page is open
    When I navigate to the "JavaScript Alerts" page
      And I accept a JavaScript alert
    Then the alert confirmation "You successfully clicked an alert" is displayed