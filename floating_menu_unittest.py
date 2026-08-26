import pytest
from playwright.sync_api import Page, expect


def test_floating_menu(page: Page):
    # Set window size to match the original test configuration
    page.set_viewport_size({"width": 1000, "height": 750})

    # Navigate to the home page
    page.goto("https://the-internet.herokuapp.com")

    # Click on the "Floating Menu" link
    page.get_by_role("link", name="Floating Menu").click()

    # Scroll to the bottom of the page
    page.locator("body").press("End")

    # Locate the first element in the floating menu ("Home")
    # Original XPath: //*[@id="menu"]/ul/li[1]/a
    floating_element = page.locator("#menu").get_by_role("link", name="Home")

    # Assert that the floating menu element is still visible after scrolling
    expect(floating_element).to_be_visible()
