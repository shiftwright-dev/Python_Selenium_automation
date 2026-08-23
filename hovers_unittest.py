import pytest
from playwright.sync_api import Page, expect


def test_hovers(page: Page):
    # Set window size to match the legacy test configuration
    page.set_viewport_size({"width": 1000, "height": 850})

    # Navigate to the internet herokuapp site
    page.goto("https://the-internet.herokuapp.com")

    # Click on the "Hovers" link
    page.get_by_role("link", name="Hovers").click()

    # Hover over the first avatar image
    first_avatar = page.get_by_role("img", name="User Avatar").first
    first_avatar.hover()

    # Locate the "View profile" link that becomes visible upon hover
    detail_hover = page.get_by_role("link", name="View profile").first

    # Assert that the "View profile" link is visible
    expect(detail_hover).to_be_visible()
