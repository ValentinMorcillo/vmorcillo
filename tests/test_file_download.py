import os
import shutil

import pytest
from playwright.sync_api import Page, expect

from configs.settings import TEST_APP_URL

DOWNLOAD_DIR = "./downloads"
TEST_FILE = "some-file.txt"


@pytest.mark.file_download
class TestFileDownload:

    def test_file_download(self, page: Page):
        # ensure download directory exists
        if not os.path.exists(DOWNLOAD_DIR):
            os.makedirs(DOWNLOAD_DIR)

        page.goto(TEST_APP_URL)

        page.get_by_role("link", name="File Download", exact=True).click()
        file_link = page.get_by_role("link", name=TEST_FILE, exact=True)
        expect(file_link).to_be_visible()

        downloaded_file_path = os.path.join(DOWNLOAD_DIR, TEST_FILE)

        try:
            with page.expect_download() as download_info:
                file_link.click()
            download_info.value.save_as(downloaded_file_path)

            assert os.path.isfile(downloaded_file_path), f"File {TEST_FILE} was not downloaded"
        finally:
            shutil.rmtree(DOWNLOAD_DIR)