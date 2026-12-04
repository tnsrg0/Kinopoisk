import allure
from playwright.sync_api import Page
from tests.ui.pages.search_page import SearchPage
from tests.ui.pages.search_results import SearchResultsPage
from config.settings import MOVIE_QUERY

@allure.feature("UI Поиск")
@allure.story("Поиск фильма по названию")
def test_search_movie_by_title(page: Page) -> None:  # Передаем page как фикстуру
    """ 110 Поиск фильма по названию """
    
    search_page = SearchPage(page)
    search_page.open()
    search_page.enter_movie_name(MOVIE_QUERY)

    with allure.step("Появление подсказки"):
        # Ожидаем появление элемента-подсказки
        search_page.movie_search_suggestion.wait_for(state="visible", timeout=10000)

    search_page.click_search()

    result_page = SearchResultsPage(page)
    
    # Получаем актуальный текст (вызываем метод со скобками ())
    actual_title = result_page.get_actual_movie_title()

    with allure.step(f"Название найденного фильма '{actual_title}' соответствует запросу '{MOVIE_QUERY}'"):
        # Используем == для точной проверки заголовка
        assert actual_title == MOVIE_QUERY, f"Ожидали фильм '{MOVIE_QUERY}', но получили '{actual_title}'"
