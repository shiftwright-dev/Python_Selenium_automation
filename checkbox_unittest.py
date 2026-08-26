from playwright.sync_api import Page, expect


def test_check_boxes(page: Page):
    # Set window size to match legacy setup
    page.set_viewport_size({"width": 1250, "height": 850})

    # Navigate to the home page
    page.goto("https://the-internet.herokuapp.com")

    # Find the link text to the specific page and click it
    page.get_by_role("link", name="Checkboxes").click()

    # Find and define first checkbox
    checkbox_1 = page.get_by_role("checkbox").first

    # Click the first checkbox
    checkbox_1.click()

    # Assert that the first checkbox is now checked
    expect(checkbox_1).to_be_checked()

    # Find and define second checkbox (which is checked by default)
    checkbox_2 = page.get_by_role("checkbox").last

    # Click the second checkbox to uncheck it
    checkbox_2.click()

    # Assert that the second checkbox is now unchecked
    expect(checkbox_2).not_to_be_checked()
