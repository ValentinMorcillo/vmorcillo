@windows
Feature: Multiple windows
  As a user, I want to open a linked page in a new window, so that I can keep the original page open

  Scenario: Opening a new window
    Given the main page is open
    When I navigate to the "Multiple Windows" page
      And I open the new window
    Then the new window is opened with the text "New Window"