import pytest
import requests
from playwright.sync_api import Page, expect

def test_broken_images(page: Page):
    # Set viewport size to match original test window size
    page.set_viewport_size({"width": 1250, "height": 850})
    
    # Navigate to the base URL
    page.goto("https://the-internet.herokuapp.com")
    
    # Click on "Broken Images" link
    page.get_by_role("link", name="Broken Images").click()
    
    # Verify we are on the correct page
    expect(page.get_by_role("heading", name="Broken Images")).to_be_visible()
    
    # Find all image elements
    image_elements = page.locator("img")
    image_count = image_elements.count()
    print(f" Total number of images on are {image_count}")
    
    broken_image_count = 0
    
    for i in range(image_count):
        img = image_elements.nth(i)
        # Get the absolute src and outerHTML using evaluate
        src = img.evaluate("el => el.src")
        outer_html = img.evaluate("el => el.outerHTML")
        
        try:
            # Use requests to check the status code of the image URL
            response = requests.get(src, stream=True, timeout=10)
            if response.status_code != 200:
                print(f"{outer_html} is broken.")
                broken_image_count += 1
        except requests.exceptions.MissingSchema:
            print("Encountered MissingSchema Exception")
        except requests.exceptions.InvalidSchema:
            print("Encountered InvalidSchema Exception")
        except Exception as e:
            print(f"Encountered Some other Exception: {str(e)}")
            
    assert broken_image_count == 0, f"The page has {broken_image_count} broken images"
