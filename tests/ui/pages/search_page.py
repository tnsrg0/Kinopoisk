import allure
from playwright.sync_api import Page
from config.settings import UI_BASE_URL


class SearchPage:
    def __init__(self, page: Page) -> None:
        self.page: Page = page

        self.search_input = page.get_by_placeholder(
            "Фильмы, сериалы, персоны"
        )
        self.search_button = page.get_by_role("button", name="Найти")
        self.advanced_search_icon = page.get_by_role(
            "link", name="Расширенный поиск"
        )
        self.close_ad_button = page.get_by_role(
            "button", name="Закрыть коммуникацию"
        )
        self.first_movie_result_title = page.locator(
            "span[class^='styles_mainTitle']"
        ).first

    def open(self) -> None:
        """Открыть сайт Кинопоиска и закрыть всплывающий баннер при наличии"""
        with allure.step("Открытие главной страницы Кинопоиска"):
            self.page.goto(UI_BASE_URL)
            self.close_ad_if_present()

    def close_ad_if_present(self) -> None:
        """Закрыть всплывающий баннер"""
        try:
            self.close_ad_button.wait_for(state="visible", timeout=5000)
            with allure.step("Баннер обнаружен, закрываем"):
                self.close_ad_button.click()
        except Exception:
            pass

    def _get_suggestion_locator(self, movie_name: str):
        """Локатор для подсказки фильма"""
        return self.page.locator("[id^='suggest-item-film-']").get_by_text(
            movie_name, exact=True
        )

    def enter_movie_name(self, movie_name: str) -> None:
        """Кликнуть по поисковой строке и ввести название фильма"""
        with allure.step(f"Ввод в поисковую строку фильма: '{movie_name}'"):
            self.search_input.click()
            self.search_input.fill(movie_name)

    def click_search_button(self) -> None:
        """Нажать на кнопку поиска (лупу)"""
        with allure.step("Нажатие на кнопку поиска (лупу)"):
            self.search_button.click()

    def click_advanced_search(self) -> None:
        """Нажать на иконку расширенного поиска"""
        with allure.step("Переход в расширенный поиск"):
            self.advanced_search_icon.click()

    def should_show_movie_in_suggestions(self, movie_name: str) -> None:
        """Проверить, что фильм отображается в подсказках поиска"""
        with allure.step(
            f"Проверка: фильм '{movie_name}' отображается в подсказках"
        ):
            suggestion = self._get_suggestion_locator(movie_name)
            suggestion.wait_for(state="visible", timeout=5000)
            assert suggestion.is_visible()

    def verify_first_result_should_be(self, movie_name: str) -> None:
        """Проверить, что первый фильм в результатах поиска
        совпадает с ожидаемым
        """
        self.close_ad_if_present()
        with allure.step(
            f"Проверка: первый результат поиска равен '{movie_name}'"
        ):
            self.first_movie_result_title.wait_for(
                state="visible", timeout=5000
            )
            actual_title = self.first_movie_result_title.text_content()
            if actual_title:
                actual_title = actual_title.strip()
            assert actual_title == movie_name, (
                f"Ошибка! Ожидали увидеть '{movie_name}', "
                f"но первый результат '{actual_title}'"
            )

    def click_first_movie_result(self) -> None:
        """Нажать на название первого фильма в результатах поиска
        для перехода на карточку
        """
        with allure.step("Нажатие на первый фильм в результатах поиска"):
            self.first_movie_result_title.wait_for(
                state="visible", timeout=5000
            )
            self.first_movie_result_title.click()
