import pytest
from playwright.sync_api import Page, expect


def test_geolocation(page: Page):
    # Set window size to match legacy setup
    page.set_viewport_size({"width": 1000, "height": 850})

    # Grant geolocation permissions and set coordinates to ensure the API works
    context = page.context
    context.grant_permissions(["geolocation"])
    context.set_geolocation({"latitude": 30.0, "longitude": 30.0})

    # Navigate to the home page
    page.goto("https://the-internet.herokuapp.com")

    # Click on "Geolocation" link
    page.get_by_role("link", name="Geolocation").click()

    # Click the "Where am I?" button
    page.get_by_role("button", name="Where am I?").click()

    # Verify the Google Maps link is displayed
    google_link = page.locator("#map-link a")
    expect(google_link).to_be_visible()
