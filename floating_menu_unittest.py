from playwright.sync_api import Page, expect


def test_floating_menu(page: Page):
    # Set window size
    page.set_viewport_size({"width": 1000, "height": 750})

    # Navigate to the home page
    page.goto("https://the-internet.herokuapp.com")

    # Click on "Floating Menu" link
    page.get_by_role("link", name="Floating Menu").click()

    # Scroll to the bottom of the page
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

    # Verify the floating menu element (Home link) is still visible after scrolling
    floating_element = page.locator("#menu").get_by_role("link", name="Home")
    expect(floating_element).to_be_visible()
