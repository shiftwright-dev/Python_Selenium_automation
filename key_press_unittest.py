import pytest
from playwright.sync_api import Page, expect


def test_key_pressing(page: Page):
    # Navigate to the target page and set viewport size
    page.goto("https://the-internet.herokuapp.com")
    page.set_viewport_size({"width": 1250, "height": 850})

    # Click on the "Key Presses" link
    page.get_by_role("link", name="Key Presses").click()

    # Press the Space key globally on the page
    page.keyboard.press("Space")

    # Verify the result message for Space key
    result_message = page.locator("#result")
    expect(result_message).to_have_text("You entered: SPACE")

    # Press the 'b' key globally on the page
    page.keyboard.press("b")

    # Verify the result message for 'B' key
    expect(result_message).to_have_text("You entered: B")
