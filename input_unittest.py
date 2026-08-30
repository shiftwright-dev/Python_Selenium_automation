from playwright.sync_api import Page, expect


def test_input_field(page: Page):
    # Set window size as in the original setup
    page.set_viewport_size({"width": 1000, "height": 850})

    # Navigate to the application
    page.goto("https://the-internet.herokuapp.com")

    # Click on the "Inputs" link
    page.get_by_role("link", name="Inputs").click()

    # Locate the number input field (input[type='number'] has the role 'spinbutton')
    input_field = page.get_by_role("spinbutton")

    # Define a value to be sent in the input field
    test_value = 1234567
    input_field.fill(str(test_value))

    # Find the value of the input field and assert it
    expect(input_field).to_have_value(str(test_value))

    # Test the arrow up key to increment the value by 1
    input_field.press("ArrowUp")

    # Assert the updated value
    expect(input_field).to_have_value(str(test_value + 1))
