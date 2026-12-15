@file_download
Feature: File download
  As a user, I want to download a file, so that I can use it on my computer

  @fixture.cleanup_download_dir
  Scenario: Downloading a file
    Given the main page is open
    When I navigate to the "File Download" page
    Then the download link for the test file is available
    When I download the test file
    Then the test file is saved in the download directory