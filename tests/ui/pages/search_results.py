import allure
from playwright.sync_api import Page

class SearchResultsPage:
    def __init__(self, page: Page) -> None:
        self.page: Page = page
        # Локатор указывает на коллекцию названий фильмов в результатах поиска
        self.movie_title_element = page.locator('a[data-test-id="next-link"] span[data-tid="45f60312"]')

    @allure.step("Получить название первого фильма в результатах поиска")
    def get_actual_movie_title(self) -> str:
        # inner_text() стабильнее для текстовых проверок, чем text_content()
        return self.movie_title_element.first.inner_text().strip()

    