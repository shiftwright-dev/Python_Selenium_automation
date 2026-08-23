from playwright.sync_api import Page, expect

def test_frames_iframe(page: Page):
    # Set viewport size to match original set_window_size(1250, 850)
    page.set_viewport_size({"width": 1250, "height": 850})
    
    # Navigate to the site
    page.goto("https://the-internet.herokuapp.com")
    
    # Click on "Frames" link
    page.get_by_role("link", name="Frames", exact=True).click()
    
    # Click on "iFrame" link
    page.get_by_role("link", name="iFrame").click()
    
    # Locate the iframe using its stable ID
    iframe = page.frame_locator("#mce_0_ifr")
    
    # Locate the edit box inside the iframe
    edit_box = iframe.locator("#tinymce")
    
    # Select all and delete the default text
    edit_box.press("Control+A")
    edit_box.press("Backspace")
    
    # Type the new text
    edit_box.fill("This is an Automated Test !!")
    
    # Select all and make it bold
    edit_box.press("Control+A")
    edit_box.press("Control+B")
    edit_box.click()
    
    # Verify the text is updated successfully
    expect(edit_box).to_have_text("This is an Automated Test !!")