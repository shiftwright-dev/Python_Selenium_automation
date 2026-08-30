import pytest
from playwright.sync_api import Page, expect


def test_form_authentication_login(page: Page):
    # Set window size to match legacy test setup
    page.set_viewport_size({"width": 1000, "height": 750})

    # Navigate to the target application
    page.goto("https://the-internet.herokuapp.com")

    # Click on the "Form Authentication" link
    page.get_by_role("link", name="Form Authentication").click()

    # Fill in the username and password
    page.get_by_label("Username").fill("tomsmith")
    page.get_by_label("Password").fill("SuperSecretPassword!")

    # Click the login button
    page.get_by_role("button", name="Login").click()

    # Verify the login message
    expect(page.locator("h4.subheader")).to_have_text(
        "Welcome to the Secure Area. When you are done click logout below."
    )

    # Click the logout button
    page.get_by_role("link", name="Logout").click()
