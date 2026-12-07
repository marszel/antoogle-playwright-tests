from playwright.sync_api import Locator, Page


class AntoogleSearchPage:
    URL = "https://antoogle.testoneo.com/"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.search_input: Locator = page.get_by_role(
            "textbox", name="Recipient's username"
        )
        self.search_button: Locator = page.get_by_role("button", name="Search!")

    def navigate(self) -> None:
        self.page.goto(self.URL)

    def search_for(self, query: str) -> None:
        self.search_input.fill(query)
        self.search_button.click()

    def get_result_cell(self, text: str) -> Locator:
        return self.page.get_by_role("cell", name=text)