import pytest
from playwright.sync_api import Page, expect


def test_infinite_scroll(page: Page):
    # Set window size to match the legacy test configuration
    page.set_viewport_size({"width": 1000, "height": 850})

    # Navigate to the home page
    page.goto("https://the-internet.herokuapp.com")

    # Click on the "Infinite Scroll" link
    page.get_by_role("link", name="Infinite Scroll").click()

    # Verify we have navigated to the infinite scroll page
    expect(page.get_by_role("heading", name="Infinite Scroll")).to_be_visible()

    # Get the initial scroll value
    initial_scroll_value = page.evaluate("document.body.scrollHeight")

    prev_height = initial_scroll_value
    # Perform up to 10 scrolls
    for _ in range(10):
        # Scroll to the bottom of the page
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

        # Wait for the scroll height to increase (replaces time.sleep)
        try:
            page.wait_for_function(
                f"document.body.scrollHeight > {prev_height}", timeout=2000
            )
        except Exception:
            # If the height doesn't increase within the timeout, stop scrolling
            break

        current_height = page.evaluate("document.body.scrollHeight")
        if current_height == prev_height:
            break
        prev_height = current_height

    # Get the final scroll value
    final_scroll_value = page.evaluate("document.body.scrollHeight")
    print(
        f"Initial Value : {initial_scroll_value} and Final Value : {final_scroll_value}"
    )

    # Assert that the scroll height increased, confirming infinite scroll worked
    assert (
        final_scroll_value > initial_scroll_value
    ), "The page height did not increase after scrolling."
