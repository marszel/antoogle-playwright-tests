import pytest
from playwright.sync_api import Page
from pages.search_page import AntoogleSearchPage


@pytest.fixture
def search_page(page: Page) -> AntoogleSearchPage:
    antoogle = AntoogleSearchPage(page)
    antoogle.navigate()
    return antoogle