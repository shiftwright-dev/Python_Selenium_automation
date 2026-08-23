from playwright.sync_api import Page, expect


def test_floating_menu(page: Page):
    # Set viewport size to match the original test's window size
    page.set_viewport_size({"width": 1000, "height": 750})

    # Navigate to the internet herokuapp homepage
    page.goto("https://the-internet.herokuapp.com")

    # Click on the "Floating Menu" link
    page.get_by_role("link", name="Floating Menu").click()

    # Scroll to the bottom of the page using the End key
    page.keyboard.press("End")

    # Verify that the first element of the floating menu ("Home") is still visible after scrolling
    floating_element = page.get_by_role("link", name="Home")
    expect(floating_element).to_be_visible()
