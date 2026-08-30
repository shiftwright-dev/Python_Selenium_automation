import pytest
from playwright.sync_api import Page, expect


def test_key_pressing(page: Page):
    # Set window size to match legacy test
    page.set_viewport_size({"width": 1250, "height": 850})

    # Navigate to the target site
    page.goto("https://the-internet.herokuapp.com")

    # Click on "Key Presses" link
    page.get_by_role("link", name="Key Presses").click()

    # Press SPACE key
    page.keyboard.press("Space")

    # Assert the result message
    result_message = page.locator("#result")
    expect(result_message).to_have_text("You entered: SPACE")

    # Press "b" key
    page.keyboard.press("b")

    # Assert the result message
    expect(result_message).to_have_text("You entered: B")
