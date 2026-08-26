import pytest
import requests
from playwright.sync_api import Page, expect


def test_broken_images(page: Page):
    # Navigate to the target URL
    page.goto("https://the-internet.herokuapp.com")
    page.set_viewport_size({"width": 1250, "height": 850})

    # Click on the "Broken Images" link
    page.get_by_role("link", name="Broken Images").click()

    # Find all image elements on the page
    image_list = page.locator("img").all()
    broken_image_count = 0
    print(f" Total number of images on are {len(image_list)}")

    for img in image_list:
        try:
            # In Playwright, get_attribute("src") returns the raw attribute.
            # Evaluating 'el => el.src' returns the fully resolved absolute URL,
            # matching Selenium's .get_attribute('src') behavior.
            src = img.evaluate("el => el.src")
            outer_html = img.evaluate("el => el.outerHTML")

            response = requests.get(src, stream=True)

            # Use status response code 200 -> indicates that the request has succeeded
            if response.status_code != 200:
                print(f"{outer_html} is broken.")
                broken_image_count += 1
        except requests.exceptions.MissingSchema:
            # MissingSchema - occurs when the complete URL is not provided
            print("Encountered MissingSchema Exception")
        except requests.exceptions.InvalidSchema:
            # InvalidSchema - no connection adapters were found
            print("Encountered InvalidSchema Exception")
        except Exception as e:
            # If errors returned by site are not invalid/missing schema print them
            print(f"Encountered Some other Exception: {str(e)}")

    assert broken_image_count == 0, f"The page has {broken_image_count} broken images"
