import pytest
from playwright.sync_api import Page, expect


def test_infinite_scroll(page: Page):
    # Set viewport size to match the original window size
    page.set_viewport_size({"width": 1000, "height": 850})

    # Navigate to the home page
    page.goto("https://the-internet.herokuapp.com")

    # Click on the "Infinite Scroll" link
    page.get_by_role("link", name="Infinite Scroll").click()

    # Get the initial scroll value
    initial_scroll_value = page.evaluate("document.body.scrollHeight")

    prev_height = initial_scroll_value
    scroll_pause_time_ms = 300

    # Range to be able to tell how many scrolls would be performed
    for _ in range(10):
        # Scroll down using PageDown key
        page.keyboard.press("PageDown")
        page.wait_for_timeout(scroll_pause_time_ms)

        current_height = page.evaluate("document.body.scrollHeight")
        # Check if scrollable space got larger
        if current_height == prev_height:
            break
        prev_height = current_height

    # Get a final value and print for comparison reasons
    final_scroll_value = page.evaluate("document.body.scrollHeight")
    print(
        f"Initial Value : {initial_scroll_value} and Final Value : {final_scroll_value}"
    )

    # Verify that the scroll height increased, confirming infinite scroll worked
    assert final_scroll_value > initial_scroll_value
