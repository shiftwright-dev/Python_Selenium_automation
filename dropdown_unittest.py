from playwright.sync_api import Page, expect


def test_dropdown(page: Page):
    page.goto("https://the-internet.herokuapp.com/dropdown")

    dropdown = page.locator("#dropdown")

    # assert how many options you have in the dropdown i.e. 3
    options = dropdown.locator("option")
    expect(options).to_have_count(3)

    # select the first option based on the index i.e. 0
    dropdown.evaluate("sel => { sel.selectedIndex = 0; sel.dispatchEvent(new Event('change')); }")

    # assert that the first option is selected
    selected_text = dropdown.evaluate("sel => sel.options[sel.selectedIndex].text")
    assert selected_text == "Please select an option"
