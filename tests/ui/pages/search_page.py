import allure
from playwright.sync_api import Page
from config.settings import UI_BASE_URL, MOVIE_QUERY

class SearchPage:
    def __init__(self, page: Page) -> None:
        self.page: Page = page
        
        self.search_input = page.locator('!!!')
        
        self.search_button = page.locator('!!!')
        
        self.movie_search_suggestion = page.locator(f"//a[starts-with(@id, 'suggest-item-film-') and text()='{MOVIE_QUERY}']")
        
        self.advanced_search_icon = page.locator('!!!')

    def open(self) -> None:
        """ Открыть сайт Кинопоиска """
        with allure.step("Открытие главной страницы Кинопоиска"):
            self.page.goto(UI_BASE_URL)

    def enter_movie_name(self, text: str) -> None:
        """ Ввести название фильма """
        with allure.step(f"Ввод в поисковую строку названия фильма: '{text}'"):
            self.search_input.fill(text)

    def click_search(self) -> None:
        """ Нажать кнопку 'Найти' """
        with allure.step("Нажатие на кнопку поиска (лупу)"):
            self.search_button.click()

    def go_to_advanced_search(self) -> None:
        """ Перейти в расширенный поиск """
        with allure.step("Нажатие на иконку расширенного поиска"):
            self.advanced_search_icon.click()
