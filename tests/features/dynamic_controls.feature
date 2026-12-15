@dynamic_controls
Feature: Dynamic controls
  As a user, I want to enable a disabled field, so that I can write text in it

  Scenario: Writing text in a field after enabling it
    Given the main page is open
    When I navigate to the "Dynamic Controls" page
      And I enable the editable field
    Then the editable field is available for editing
    When I write a random text in the editable field
    Then the editable field shows the written text