from playwright.sync_api import Page, expect


def test_basic_auth(page: Page):
    # Set window size to match legacy test configuration
    page.set_viewport_size({"width": 1250, "height": 850})

    # Navigate to the home page
    page.goto("https://the-internet.herokuapp.com")

    # Click on the 'Basic Auth' link
    page.get_by_role("link", name="Basic Auth").click()

    # Navigate to the basic auth URL with credentials embedded
    page.goto("https://admin:admin@the-internet.herokuapp.com/basic_auth")

    # Verify the successful authentication message is visible on the page
    expect(
        page.get_by_text("Congratulations! You must have the proper credentials.")
    ).to_be_visible()
