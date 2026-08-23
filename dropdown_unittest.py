import pytest
from playwright.sync_api import Page, expect


def test_dropdown(page: Page):
    # Navigate to the target page
    page.goto("https://the-internet.herokuapp.com/dropdown")

    # Locate the dropdown element
    dropdown = page.locator("#dropdown")

    # Assert how many options you have in the dropdown i.e. 3
    options = dropdown.locator("option")
    expect(options).to_have_count(3)

    # Select the first option based on the index i.e. 0
    dropdown.evaluate("el => { el.selectedIndex = 0; el.dispatchEvent(new Event('change')); }")

    # Assert that the first option is selected
    expect(dropdown.locator("option:checked")).to_have_text(
        "Please select an option"
    )
