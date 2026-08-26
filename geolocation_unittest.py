import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="function")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "permissions": ["geolocation"],
        "geolocation": {"latitude": 37.774929, "longitude": -122.419416},
        "viewport": {"width": 1000, "height": 850},
    }


def test_geolocation(page: Page):
    # Navigate to the home page
    page.goto("https://the-internet.herokuapp.com")

    # Click on the Geolocation link
    page.get_by_role("link", name="Geolocation").click()

    # Click the "Where am I?" button to trigger geolocation retrieval
    page.get_by_role("button", name="Where am I?").click()

    # Verify that the Google Maps link is displayed
    google_link = page.locator("#map-link a")
    expect(google_link).to_be_visible()
