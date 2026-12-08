from playwright.sync_api import expect
from pages.search_page import AntoogleSearchPage


def test_should_display_search_elements_on_load(search_page: AntoogleSearchPage) -> None:
    expect(search_page.page).to_have_title("The Antoogle Search Page")
    expect(search_page.search_input).to_be_visible()
    expect(search_page.search_input).to_be_empty()
    expect(search_page.search_button).to_be_enabled()


def test_should_display_search_query_in_results(search_page: AntoogleSearchPage) -> None:
    query = "Playwright Python"
    search_page.search_for(query)

    result_cell = search_page.get_result_cell(query)
    expect(result_cell).to_be_visible()