import pytest
from playwright.sync_api import Page, expect


def test_download_secure(page: Page):
    # Set window size
    page.set_viewport_size({"width": 1000, "height": 750})

    # Navigate to the target site
    page.goto("https://the-internet.herokuapp.com")

    # Click on "Redirect Link"
    page.get_by_role("link", name="Redirect Link").click()

    # Click on "here"
    page.get_by_role("link", name="here").click()

    # Click on "500"
    page.get_by_role("link", name="500", exact=True).click()
    # Assert to see if the loaded page has the correct message
    expect(page.locator("p")).to_contain_text(
        "This page returned a 500 status code."
    )
    # Go back one page
    page.go_back()

    # Click on "404"
    page.get_by_role("link", name="404", exact=True).click()
    expect(page.locator("p")).to_contain_text(
        "This page returned a 404 status code."
    )
    page.go_back()

    # Click on "301"
    page.get_by_role("link", name="301", exact=True).click()
    expect(page.locator("p")).to_contain_text(
        "This page returned a 301 status code."
    )
    page.go_back()

    # Click on "200"
    page.get_by_role("link", name="200", exact=True).click()
    expect(page.locator("p")).to_contain_text(
        "This page returned a 200 status code."
    )
    page.go_back()
