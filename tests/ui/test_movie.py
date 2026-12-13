import allure
from playwright.sync_api import Page
from tests.ui.pages.search_page import SearchPage
from tests.ui.pages.movie_page import MovieCardPage
from config.settings import MOVIE_QUERY

@allure.title("Переход из результатов поиска на карточку фильма")
def test_navigate_to_movie_card(page: Page) -> None:
    """Переход из результатов поиска на карточку фильма"""
    
    search_page = SearchPage(page)
    movie_card_page = MovieCardPage(page)

    with allure.step("Поиск фильма и проверка результатов выдачи"):
        search_page.open()
        search_page.enter_movie_name(MOVIE_QUERY)
        search_page.click_search_button()
        search_page.verify_first_result_should_be(MOVIE_QUERY)

    with allure.step(f"Переход на карточку фильма '{MOVIE_QUERY}'"):
        search_page.click_first_movie_result()

    with allure.step("Результат соответствует запросу"):
        movie_card_page.verify_page_title_matches(MOVIE_QUERY)
