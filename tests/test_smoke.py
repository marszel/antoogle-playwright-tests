from playwright.sync_api import Page, expect


def test_antoogle_page_loads(page: Page) -> None:
    page.goto("https://antoogle.testoneo.com/")
    expect(page).to_have_title("The Antoogle Search Page")