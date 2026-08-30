import pytest
from playwright.sync_api import Page, expect


def test_geolocation(page: Page):
    # Grant geolocation permissions and set a mock location to ensure the browser can retrieve coordinates
    page.context.grant_permissions(["geolocation"], origin="https://the-internet.herokuapp.com")
    page.context.set_geolocation({"latitude": 48.8584, "longitude": 2.2945})

    # Set window size
    page.set_viewport_size({"width": 1000, "height": 850})

    # Navigate to the home page
    page.goto("https://the-internet.herokuapp.com")

    # Click on the Geolocation link
    page.get_by_role("link", name="Geolocation").click()

    # Click the "Where am I?" button
    page.get_by_role("button", name="Where am I?").click()

    # Verify that the Google Maps link is displayed after getting the geolocation
    google_link = page.locator("#map-link a")
    expect(google_link).to_be_visible()
