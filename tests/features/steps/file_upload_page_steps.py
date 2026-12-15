from behave import then, when

from pages.file_upload_page import FileUploadPage
from tests.features.fixtures import get_file_for_upload


@when('I upload the test file')
def step_upload_test_file(context):
    file_upload_page: FileUploadPage = context.page_factory.get_page(FileUploadPage)
    file_upload_page.wait_for_page_to_load()

    context.file_for_upload = get_file_for_upload(context.test_config)
    file_upload_page.upload_file(context.file_for_upload)


@then('the uploaded file name is correct')
def step_check_uploaded_file_name(context):
    file_upload_page: FileUploadPage = context.page_factory.get_page(FileUploadPage)

    actual_name = file_upload_page.get_uploaded_file_name()
    assert actual_name == context.file_for_upload.name, \
        f"Expected uploaded file name '{context.file_for_upload.name}', but got '{actual_name}'"