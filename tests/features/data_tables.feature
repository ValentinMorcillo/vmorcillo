@data_tables
Feature: Data tables
  As a user, I want to see the amounts due, so that I can check their total

  Scenario: Checking the total of all dues
    Given the main page is open
    When I navigate to the "Sortable Data Tables" page
    Then the total of all dues in the Example 1 table is 251.0