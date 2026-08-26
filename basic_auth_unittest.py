import pytest
from playwright.sync_api import Page, expect


def test_basic_auth(page: Page):
    # Set window size to match the legacy test's window size
    page.set_viewport_size({"width": 1250, "height": 850})

    # Navigate to the home page
    page.goto("https://the-internet.herokuapp.com")

    # Click on the 'Basic Auth' link
    page.get_by_role("link", name="Basic Auth").click()

    # Navigate to the basic auth URL with embedded credentials
    page.goto("https://admin:admin@the-internet.herokuapp.com/basic_auth")

    # Verify the successful authentication message is present on the page
    successful_authentication = (
        "Congratulations! You must have the proper credentials."
    )
    expect(page.locator("body")).to_contain_text(successful_authentication)
