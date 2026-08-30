from playwright.sync_api import Page, expect


def test_check_boxes(page: Page):
    # Set viewport size to match the original window size
    page.set_viewport_size({"width": 1250, "height": 850})

    # Navigate to the target site
    page.goto("https://the-internet.herokuapp.com")

    # Click the link text to the specific page
    page.get_by_role("link", name="Checkboxes").click()

    # Find and define first checkbox
    checkbox_1 = page.get_by_role("checkbox").first

    # Click the first checkbox
    checkbox_1.click()

    # Assert that the first checkbox is checked
    expect(checkbox_1).to_be_checked()

    # Find and define second checkbox (checked by default)
    checkbox_2 = page.get_by_role("checkbox").last

    # Click the second checkbox (unchecking it)
    checkbox_2.click()

    # Assert that the second checkbox is unchecked
    expect(checkbox_2).not_to_be_checked()
