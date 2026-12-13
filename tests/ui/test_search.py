import allure
from playwright.sync_api import Page
from tests.ui.pages.search_page import SearchPage
from config.settings import MOVIE_QUERY


@allure.title("Поиск фильма по названию")
def test_search_movie_by_title(page: Page) -> None:
    """Поиск фильма по названию"""
    search_page = SearchPage(page)

    with allure.step("Открытие главной страницы Кинопоиска"):
        search_page.open()

    with allure.step(
        f"Ввод названия фильма '{MOVIE_QUERY}' "
        "в поисковую строку"
    ):
        search_page.enter_movie_name(MOVIE_QUERY)

    with allure.step(
        f"Проверка: фильм '{MOVIE_QUERY}' "
        "отображается в выпадающих подсказках"
    ):
        search_page.should_show_movie_in_suggestions(MOVIE_QUERY)

    with allure.step("Нажатие на кнопку поиска (лупу)"):
        search_page.click_search_button()

    with allure.step(
        f"Проверка: первый результат поиска "
        f"на странице равен '{MOVIE_QUERY}'"
    ):
        search_page.verify_first_result_should_be(MOVIE_QUERY)
