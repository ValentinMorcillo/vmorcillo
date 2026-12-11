from pathlib import Path

import pytest

from configs.settings import TEST_APP_URL
from framework.ui.browser.browser import Browser
from pages.file_upload_page import FileUploadPage
from pages.main_page import MainPage


@pytest.mark.file_upload
class TestFileUpload:

    def test_uploaded_file_name_should_be_correct(self, browser: Browser, file_for_upload: Path):
        browser.open_url(TEST_APP_URL)

        main_page = MainPage(browser.page)
        main_page.click_navigation_link("File Upload")

        file_upload_page = FileUploadPage(browser.page)
        file_upload_page.wait_for_page_to_load()
        assert file_upload_page.is_page_open(), "File Upload page is not opened"

        file_upload_page.upload_file(file_for_upload)

        uploaded_file_name = file_upload_page.get_uploaded_file_name()
        assert uploaded_file_name == file_for_upload.name, \
            f"Expected uploaded file name '{file_for_upload.name}', but got '{uploaded_file_name}'"