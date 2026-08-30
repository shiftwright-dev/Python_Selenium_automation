import pytest
from playwright.sync_api import Page, expect

def test_slider(page: Page):
    # Navigate to the horizontal slider page
    page.goto("https://the-internet.herokuapp.com/horizontal_slider")

    # Locate the slider element using the most semantic locator
    slider = page.get_by_role("slider")

    # Move the slider to the right twice
    slider.press("ArrowRight")
    slider.press("ArrowRight")

    # Assert that the slider value is equal to 1
    expect(slider).to_have_value("1")
