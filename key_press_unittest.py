import pytest
from playwright.sync_api import Page, expect


def test_key_pressing(page: Page):
    # Set window size to match the original test setup
    page.set_viewport_size({"width": 1250, "height": 850})

    # Navigate to the target application
    page.goto("https://the-internet.herokuapp.com")

    # Click on the "Key Presses" link
    page.get_by_role("link", name="Key Presses").click()

    # Press the SPACE key
    page.keyboard.press("Space")

    # Verify the result message
    action_status_message = page.locator("#result")
    expect(action_status_message).to_have_text("You entered: SPACE")

    # Press the "b" key
    page.keyboard.press("b")

    # Verify the updated result message
    expect(action_status_message).to_have_text("You entered: B")
