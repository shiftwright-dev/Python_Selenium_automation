from playwright.sync_api import Page, expect


def test_form_authentication_login(page: Page):
    # Set viewport size to match the original window size (1000, 750)
    page.set_viewport_size({"width": 1000, "height": 750})

    # Navigate to the internet herokuapp home page
    page.goto("https://the-internet.herokuapp.com")

    # Click on the "Form Authentication" link
    page.get_by_role("link", name="Form Authentication").click()

    # Fill in the credentials
    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")

    # Click the Login button
    page.get_by_role("button", name="Login").click()

    # Verify the welcome message in the secure area
    login_message = page.get_by_role("heading", level=4)
    expect(login_message).to_have_text(
        "Welcome to the Secure Area. When you are done click logout below."
    )

    # Click the Logout button
    page.get_by_role("link", name="Logout").click()
