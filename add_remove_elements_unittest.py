from playwright.sync_api import Page, expect


def test_add_remove_elements(page: Page):
    # Set window size
    page.set_viewport_size({"width": 1250, "height": 850})

    # Navigate to the-internet homepage
    page.goto("https://the-internet.herokuapp.com")

    # Click on "Add/Remove Elements" link
    page.get_by_role("link", name="Add/Remove Elements").click()

    # Click "Add Element" button 10 times
    add_button = page.get_by_role("button", name="Add Element")
    for _ in range(10):
        add_button.click()

    # Click the added elements 8 times to remove them
    # Since they are removed from the DOM, we always click the first available one
    delete_buttons = page.locator(".added-manually")
    for _ in range(8):
        delete_buttons.first.click()

    # Assert that the remaining elements count is exactly 2
    expect(delete_buttons).to_have_count(2)
