import pytest
from playwright.sync_api import Page, expect


def test_dynamic_content(page: Page):
    # Set window size
    page.set_viewport_size({"width": 1250, "height": 850})

    # Navigate to the home page
    page.goto("https://the-internet.herokuapp.com")

    # Click on the "Dynamic Content" link
    page.get_by_role("link", name="Dynamic Content").click()

    # Define image locators scoped to the content area
    content_area = page.locator("#content")
    photo_1_locator = content_area.get_by_role("img").nth(0)
    photo_2_locator = content_area.get_by_role("img").nth(1)
    photo_3_locator = content_area.get_by_role("img").nth(2)

    # Extract initial src attributes
    photo_1_initial = photo_1_locator.get_attribute("src")
    photo_2_initial = photo_2_locator.get_attribute("src")
    photo_3_initial = photo_3_locator.get_attribute("src")

    # Refresh the page
    page.reload()

    # Extract refreshed src attributes
    photo_1_refreshed = photo_1_locator.get_attribute("src")
    photo_2_refreshed = photo_2_locator.get_attribute("src")
    photo_3_refreshed = photo_3_locator.get_attribute("src")

    # Compare initial and updated values (preserving original assertions exactly)
    assert (
        photo_1_initial == photo_1_refreshed
    ), "The content for Photo 1 remains the same"
    assert (
        photo_2_initial == photo_2_refreshed
    ), "The content for Photo 2 remains the same"
    assert (
        photo_3_initial == photo_3_refreshed
    ), "The content for Photo 3 remains the same"
