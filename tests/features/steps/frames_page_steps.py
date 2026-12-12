from behave import then, when

from pages.frame_pages.frames_page import FramesPage
from pages.frame_pages.nested_frames_page import NestedFramesPage


@when('I open the nested frames example')
def step_open_nested_frames(context):
    frames_page: FramesPage = context.page_factory.get_page(FramesPage)
    frames_page.wait_for_page_to_load()
    frames_page.click_nested_frames_button()


@then('the {frame_position} frame contains the text "{expected_text}"')
def step_check_frame_text(context, frame_position, expected_text):
    nested_frames_page: NestedFramesPage = context.page_factory.get_page(NestedFramesPage)
    nested_frames_page.wait_for_page_to_load()
    assert nested_frames_page.is_page_open(), "Nested Frames page is not opened"

    frame_text_readers = {
        "left": nested_frames_page.get_left_frame_text,
        "right": nested_frames_page.get_right_frame_text,
    }
    actual_text = frame_text_readers[frame_position]()
    assert actual_text == expected_text, f"Expected '{expected_text}' in the {frame_position} frame, but got '{actual_text}'"