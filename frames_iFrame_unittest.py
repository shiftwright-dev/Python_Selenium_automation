import pytest
from playwright.sync_api import Page, expect

def test_frames_iframe(page: Page):
    # Set window size to match the original test
    page.set_viewport_size({"width": 1250, "height": 850})
    
    # Navigate to the home page
    page.goto("https://the-internet.herokuapp.com")
    
    # Navigate to Frames -> iFrame
    page.get_by_role("link", name="Frames", exact=True).click()
    page.get_by_role("link", name="iFrame").click()
    
    # Locate the iframe and the editor body inside it
    iframe = page.frame_locator("iframe")
    editor = iframe.locator("#tinymce")
    
    # Verify the initial content is present
    expect(editor).to_have_text("Your content goes here.")
    
    # Clear the existing text
    editor.click()
    page.keyboard.press("Control+A")
    page.keyboard.press("Backspace")
    
    # Type the new text
    editor.press_sequentially("This is an Automated Test !!")
    
    # Select all and apply bold formatting
    page.keyboard.press("Control+A")
    page.keyboard.press("Control+B")
    
    # Click to deselect/focus
    editor.click()
    
    # Assert the text was updated and bolded (TinyMCE wraps bold text in <strong> or <b> tags)
    expect(editor).to_have_text("This is an Automated Test !!")
    expect(iframe.locator("#tinymce strong, #tinymce b")).to_have_text("This is an Automated Test !!")
