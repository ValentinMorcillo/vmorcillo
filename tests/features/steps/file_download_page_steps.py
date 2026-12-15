from behave import then, when

from framework.utils import file_utils
from framework.utils.config_parser import get_config_value
from pages.file_download_page import FileDownloadPage


def get_test_file_name(context) -> str:
    return get_config_value(context.test_config, "download_file_name", required=True)


@then('the download link for the test file is available')
def step_check_download_link(context):
    file_download_page: FileDownloadPage = context.page_factory.get_page(FileDownloadPage)
    file_download_page.wait_for_page_to_load()
    assert file_download_page.is_page_open(), "File Download page is not opened"

    file_name = get_test_file_name(context)
    assert file_download_page.is_file_enabled(file_name), f"Download link for '{file_name}' is not available"


@when('I download the test file')
def step_download_test_file(context):
    file_download_page: FileDownloadPage = context.page_factory.get_page(FileDownloadPage)
    context.downloaded_file_path = file_download_page.download_file(get_test_file_name(context), context.download_dir)


@then('the test file is saved in the download directory')
def step_check_file_saved(context):
    assert file_utils.is_file_exist(context.downloaded_file_path), \
        f"File '{context.downloaded_file_path}' was not downloaded"