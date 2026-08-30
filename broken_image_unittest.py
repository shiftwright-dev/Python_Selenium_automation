import pytest
from playwright.sync_api import Page, expect


def test_broken_images(page: Page):
    # Navigate to the base URL
    page.goto("https://the-internet.herokuapp.com")
    page.set_viewport_size({"width": 1250, "height": 850})

    # Click on "Broken Images" link
    page.get_by_role("link", name="Broken Images").click()

    # Find all image elements
    image_elements = page.locator("img").all()
    broken_image_count = 0
    print(f" Total number of images on are {len(image_elements)}")

    for img in image_elements:
        # Get the absolute URL of the image using JS evaluation
        src = img.evaluate("el => el.src")
        outer_html = img.evaluate("el => el.outerHTML")

        try:
            # Use Playwright's built-in request context to check the image status
            response = page.request.get(src)

            # Check if the status code is not 200
            if response.status != 200:
                print(f"{outer_html} is broken.")
                broken_image_count += 1
        except Exception as e:
            # Catch any network or schema-related exceptions
            print(f"Encountered Some other Exception: {str(e)}")
            broken_image_count += 1

    # Assert that there are no broken images
    assert (
        broken_image_count == 0
    ), f"The page has {broken_image_count} broken images"
