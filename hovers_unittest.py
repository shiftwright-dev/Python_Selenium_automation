from playwright.sync_api import Page, expect


def test_hovers(page: Page):
    # Set window size to match legacy test
    page.set_viewport_size({"width": 1000, "height": 850})

    # Navigate to the-internet homepage
    page.goto("https://the-internet.herokuapp.com")

    # Click on the "Hovers" link
    page.get_by_role("link", name="Hovers").click()

    # Hover over the first user avatar image
    first_avatar = page.get_by_role("img", name="User Avatar").first
    first_avatar.hover()

    # Verify that the "View profile" link is visible
    view_profile_link = page.get_by_role("link", name="View profile").first
    expect(view_profile_link).to_be_visible()
