from playwright.sync_api import Page, expect

def test_dynamic_content(page: Page):
    page.goto("https://the-internet.herokuapp.com")
    page.set_viewport_size({"width": 1250, "height": 850})

    page.get_by_role("link", name="Dynamic Content").click()

    # Define elements and extract the attribute
    images = page.locator("#content .row img")
    
    # Ensure the elements are loaded and visible
    expect(images.nth(2)).to_be_visible()

    photo_1_initial = images.nth(0).get_attribute("src")
    photo_2_initial = images.nth(1).get_attribute("src")
    photo_3_initial = images.nth(2).get_attribute("src")

    page.reload()

    # Get the values of updated elements
    photo_1_refreshed = images.nth(0).get_attribute("src")
    photo_2_refreshed = images.nth(1).get_attribute("src")
    photo_3_refreshed = images.nth(2).get_attribute("src")

    # Compare initial and updated values
    assert photo_1_initial == photo_1_refreshed, "The content for Photo 1 remains the same"
    assert photo_2_initial == photo_2_refreshed, "The content for Photo 2 remains the same"
    assert photo_3_initial == photo_3_refreshed, "The content for Photo 3 remains the same"
