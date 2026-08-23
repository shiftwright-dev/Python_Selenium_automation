from playwright.sync_api import Page


def test_infinite_scroll(page: Page):
    # Set window size to match legacy setup
    page.set_viewport_size({"width": 1000, "height": 850})

    # Navigate to the internet herokuapp
    page.goto("https://the-internet.herokuapp.com")

    # Click on the "Infinite Scroll" link
    page.get_by_role("link", name="Infinite Scroll").click()

    # Get the initial scroll value
    initial_scroll_value = page.evaluate("document.body.scrollHeight")

    prev_height = initial_scroll_value
    # Scroll down up to 10 times
    for _ in range(10):
        page.keyboard.press("PageDown")
        # Wait time between each scroll down - 0.3 seconds
        page.wait_for_timeout(300)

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

    # Verify that the page successfully scrolled and loaded more content
    assert final_scroll_value > initial_scroll_value
