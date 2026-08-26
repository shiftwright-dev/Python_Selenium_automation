import pytest
from playwright.sync_api import Page, expect


def test_add_remove_elements(page: Page):
    # Navigate to the internet herokuapp site
    page.goto("https://the-internet.herokuapp.com")
    page.set_viewport_size({"width": 1250, "height": 850})

    # Click on "Add/Remove Elements" link
    page.get_by_role("link", name="Add/Remove Elements").click()

    # Click "Add Element" button 10 times
    add_button = page.get_by_role("button", name="Add Element")
    for _ in range(10):
        add_button.click()

    # Click the "Delete" buttons 8 times
    delete_buttons = page.get_by_role("button", name="Delete")
    for _ in range(8):
        delete_buttons.first.click()

    # Assert that the number of remaining elements is exactly 2
    expect(delete_buttons).to_have_count(2)
