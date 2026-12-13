import allure
from playwright.sync_api import Page


class AdvancedSearchPage:
    def __init__(self, page: Page) -> None:
        self.page = page

        self.content_type_dropdown = page.locator(
            'select[class="text el_17"]'
        )
        self.genre_dropdown = page.locator('select[id="m_act[genre]"]')
        self.search_button = page.locator(
            'input[class="el_18 submit nice_button"]'
        )
        self.result_cards = page.locator('div.info')

    def select_content_type_series(self) -> None:
        """Выбрать тип контента 'Сериалы'"""
        with allure.step("В поле 'Что искать?' выбираем значение 'Сериалы'"):
            self.content_type_dropdown.click()
            self.content_type_dropdown.select_option(value="serial")

    def select_genre_detective(self) -> None:
        """Из списка 'Жанры' выбрать жанр 'Детектив'"""
        with allure.step("Выбор жанра 'Детектив'"):
            self.genre_dropdown.click()
            self.genre_dropdown.select_option(value="17")

    def click_search_button(self) -> None:
        """Нажать кнопку 'поиск'"""
        with allure.step("Нажатие на кнопку 'Поиск'"):
            self.search_button.click()

    def verify_results_are_series(self) -> None:
        """Проверить, что каждый результат поиска — это сериал"""
        with allure.step(
            "Проверка: все результаты соответствуют типу 'сериал'"
        ):
            self.result_cards.first.wait_for(state="visible", timeout=5000)
            all_titles = self.result_cards.locator(
                'p.name a'
            ).all_text_contents()
            for title in all_titles:
                assert "сериал" in title.lower(), (
                    f"Ошибка! Нашли не "
                    f"сериал: '{title}'"
                )

    def verify_results_are_detectives(self) -> None:
        """Проверить, что каждый результат поиска имеет жанр детектив"""
        with allure.step(
            "Проверка: все результаты соответствуют жанру 'детектив'"
        ):
            self.result_cards.first.wait_for(state="visible", timeout=5000)
            all_texts = self.result_cards.locator(
                'span.gray'
            ).all_text_contents()
            genre_lines = [
                text for text in all_texts if '(' in text and ')' in text
            ]
            for line in genre_lines:
                assert "детектив" in line.lower(), (
                    f"Ошибка! В жанрах нет "
                    f"детектива: '{line.strip()}'"
                )
