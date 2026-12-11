import allure
from playwright.sync_api import Page
from tests.ui.pages.search_page import SearchPage
from tests.ui.pages.advanced_search_page import AdvancedSearchPage

@allure.title("Расширенный поиск сериалов  по типу контента и жанру")
def test_advanced_search_by_type_and_genre(page: Page) -> None:
    """Расширенный поиск сериалов  по типу контента и жанру"""
    
    search_page = SearchPage(page)
    advanced_search_page = AdvancedSearchPage(page)

    with allure.step("Открыть сайт Кинопоиска и нажать на иконку расширенного поиска (“ползунки”) в строке поиска"):
        search_page.open()
        search_page.click_advanced_search()

    with allure.step("   "):
        advanced_search_page.

    with allure.step("Нажать на выпадающий список “Что искать?”"):
        

    with allure.step("Выбрать значение “Сериалы”"):


    with allure.step("Из списка “Жанры” выбрать значение “Детектив”"):


    with allure.step("Нажать кнопку “поиск”"):


    with allure.step(
        "Открывается страница с результатами поиска." \
        "Отображаемые результаты соответствуют выбранным фильтрам:" \
        "тип контента - сериалы, жанр - детектив"
    ):
        