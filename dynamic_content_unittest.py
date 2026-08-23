from playwright.sync_api import Page


def test_dynamic_content(page: Page):
    # Set window size
    page.set_viewport_size({"width": 1250, "height": 850})

    # Navigate to the home page
    page.goto("https://the-internet.herokuapp.com")

    # Click on the "Dynamic Content" link
    page.get_by_role("link", name="Dynamic Content").click()

    # Locate the images in the dynamic content rows
    images = page.locator("#content .row img")

    # Extract initial src attributes
    photo_1_initial = images.nth(0).get_attribute("src")
    photo_2_initial = images.nth(1).get_attribute("src")
    photo_3_initial = images.nth(2).get_attribute("src")

    # Refresh the page
    page.reload()

    # Extract refreshed src attributes
    photo_1_refreshed = images.nth(0).get_attribute("src")
    photo_2_refreshed = images.nth(1).get_attribute("src")
    photo_3_refreshed = images.nth(2).get_attribute("src")

    # Compare initial and updated values (preserving original assertions and messages)
    assert (
        photo_1_initial == photo_1_refreshed
    ), "The content for Photo 1 remains the same"
    assert (
        photo_2_initial == photo_2_refreshed
    ), "The content for Photo 2 remains the same"
    assert (
        photo_3_initial == photo_3_refreshed
    ), "The content for Photo 3 remains the same"
