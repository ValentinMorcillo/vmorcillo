@basic_auth
Feature: Basic authentication
  As a user with valid credentials, I want to open a protected page, so that I can see its content

  @fixture.set_basic_auth
  Scenario: Accessing a protected page with valid credentials
    Given the main page is open
    When I navigate to the "Basic Auth" page
    Then access is granted with the message "Congratulations! You must have the proper credentials"