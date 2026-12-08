import pytest
from playwright.sync_api import expect
from pages.search_page import AntoogleSearchPage


def test_should_display_search_elements_on_load(search_page: AntoogleSearchPage) -> None:
    expect(search_page.page).to_have_title("The Antoogle Search Page")
    expect(search_page.search_input).to_be_visible()
    expect(search_page.search_input).to_be_empty()
    expect(search_page.search_button).to_be_enabled()
    expect(search_page.results_heading).not_to_be_visible()

def test_should_display_all_default_results_on_empty_search(search_page: AntoogleSearchPage) -> None:
    search_page.submit_empty_search()

    expect(search_page.results_heading).to_be_visible()
    expect(search_page.result_cells).to_have_count(10)
    expect(search_page.get_result_cell("Man of Few Words")).to_be_visible()

@pytest.mark.parametrize(
    "query",
    [
        "Down To Earth",
        "Throw In the Towel",
        "Barking Up The Wrong Tree",
        "All Greek To Me",
        "There's No I in Team",
        "Plot Thickens",
        "Ring Any Bells?",
        "Every Cloud Has a Silver Lining",
        "Man of Few Words",
        "Playwright Python"
    ]
)
def test_should_display_matching_result_for_query(search_page: AntoogleSearchPage, query: str) -> None:
    search_page.search_for(query)

    expect(search_page.results_heading).to_be_visible()
    expect(search_page.first_result_cell).to_have_text(query)