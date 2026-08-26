import pytest
from playwright.sync_api import Page, expect


def test_hovers(page: Page):
    # Set window size to match legacy test setup
    page.set_viewport_size({"width": 1000, "height": 850})

    # Navigate to the-internet homepage
    page.goto("https://the-internet.herokuapp.com")

    # Click on the "Hovers" link
    page.get_by_role("link", name="Hovers").click()

    # Locate the first user avatar image and hover over it
    avatar = page.get_by_role("img", name="User Avatar").first
    avatar.hover()

    # Locate the "View profile" link that appears on hover
    view_profile_link = page.get_by_role("link", name="View profile").first

    # Assert that the "View profile" link is visible
    expect(view_profile_link).to_be_visible()
