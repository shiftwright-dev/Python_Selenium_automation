from playwright.sync_api import Page, expect


def test_frames_i_frame(page: Page):
    # Navigate to the application and set the viewport size
    page.goto("https://the-internet.herokuapp.com")
    page.set_viewport_size({"width": 1250, "height": 850})

    # Navigate to Frames -> iFrame
    page.get_by_role("link", name="Frames", exact=True).click()
    page.get_by_role("link", name="iFrame").click()

    # Locate the iframe
    iframe = page.frame_locator("#mce_0_ifr")

    # Find the element within the iframe using the text
    edit_box = iframe.get_by_text("Your content goes here.")
    expect(edit_box).to_be_visible()

    # Clear the text using keyboard shortcuts
    edit_box.click()
    edit_box.press("Control+A")
    edit_box.press("Backspace")

    # Find the updated element by ID and type the new text
    updated_edit_box = iframe.locator("#tinymce")
    updated_edit_box.press_sequentially("This is an Automated Test !!")

    # Select all text and apply bold formatting
    updated_edit_box.press("Control+A")
    updated_edit_box.press("Control+B")
    updated_edit_box.click()

    # Verify the text was updated successfully
    expect(updated_edit_box).to_have_text("This is an Automated Test !!")
