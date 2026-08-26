import pytest
from playwright.sync_api import Page, expect


def test_download_secure(page: Page):
    # Set window size
    page.set_viewport_size({"width": 1000, "height": 750})

    # Navigate to the site
    page.goto("https://the-internet.herokuapp.com")

    # Click "Redirect Link"
    page.get_by_role("link", name="Redirect Link").click()

    # Click "here" to go to status codes page
    page.get_by_role("link", name="here").click()

    # Click "500"
    page.get_by_role("link", name="500").click()
    # Assert to see if the loaded page has the correct message
    expect(
        page.get_by_text("This page returned a 500 status code.")
    ).to_be_visible()
    # Go back one page
    page.go_back()

    # Click "404"
    page.get_by_role("link", name="404").click()
    expect(
        page.get_by_text("This page returned a 404 status code.")
    ).to_be_visible()
    page.go_back()

    # Click "301"
    page.get_by_role("link", name="301").click()
    expect(
        page.get_by_text("This page returned a 301 status code.")
    ).to_be_visible()
    page.go_back()

    # Click "200"
    page.get_by_role("link", name="200").click()
    expect(
        page.get_by_text("This page returned a 200 status code.")
    ).to_be_visible()
    page.go_back()
