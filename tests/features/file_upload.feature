@file_upload
Feature: File upload
  As a user, I want to upload a file, so that I can share it with the application

  Scenario: Uploading a file
    Given the main page is open
    When I navigate to the "File Upload" page
      And I upload the test file
    Then the uploaded file name is correct