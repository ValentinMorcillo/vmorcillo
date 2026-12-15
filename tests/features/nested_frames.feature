@frames
Feature: Nested frames
  As a user, I want to read the content of nested frames, so that I can see what each frame shows

  Scenario: Reading the text of the left and right frames
    Given the main page is open
    When I navigate to the "Frames" page
      And I open the nested frames example
    Then the left frame contains the text "LEFT"
      And the right frame contains the text "RIGHT"