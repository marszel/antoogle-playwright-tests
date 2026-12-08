from playwright.sync_api import Locator, Page


class AntoogleSearchPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.search_input: Locator = page.get_by_role(
            "textbox", name="Recipient's username"
        )
        self.search_button: Locator = page.get_by_role("button", name="Search!")
        self.results_heading: Locator = page.get_by_text("Results:")
        self.result_cells: Locator = page.get_by_role("cell")
        self.first_result_cell: Locator = self.result_cells.first

    def navigate(self) -> None:
        self.page.goto("/")

    def search_for(self, query: str) -> None:
        self.search_input.fill(query)
        self.search_button.click()

    def submit_empty_search(self):
        self.search_button.click()

    def get_result_cell(self, text: str) -> Locator:
        return self.page.get_by_role("cell", name=text)