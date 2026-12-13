import allure
from playwright.sync_api import Page


class MovieCardPage:
    def __init__(self, page: Page) -> None:
        self.page = page

        self.main_title = page.locator(
            "span[class^='styles_mainTitle']"
        ).first
        self.actors_list = page.locator("ul[class^='styles_list_']")

    def verify_page_title_matches(self, movie_name: str) -> None:
        """Заголовок карточки соответствует ожидаемому тексту"""
        with allure.step("Результат соответствует запросу"):
            self.main_title.wait_for(state="visible", timeout=5000)
            actual_title = self.main_title.text_content().strip()

            assert actual_title == movie_name, (
                f"Ошибка! Ожидали карточку фильма '{movie_name}', "
                f"но открылась '{actual_title}'"
            )

    def click_actor_by_name(self, actor_name: str) -> None:
        """Найти актера на карточке фильма по имени и кликнуть на него"""
        with allure.step(f"Переход на карточку актера '{actor_name}'"):
            actor_link = self.actors_list.get_by_text(actor_name, exact=True)
            actor_link.click()
