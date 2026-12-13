import allure
from playwright.sync_api import Page


class ActorCardPage:
    def __init__(self, page: Page) -> None:
        self.page = page

        self.actor_name = page.locator("h1[class^='styles_primaryName']")
        self.actor_photo = page.locator("div[class^='styles_photo'] img")
        self.birth_block = page.locator("div[data-tid='71455188']")
        self.best_movies_links = page.locator(
            "div[class^='styles_bestMovies'] a[data-test-id='next-link']"
        )

    def verify_page_actor_name(self, expected_name: str) -> None:
        """Проверить, что имя актера соответствует ожидаемому"""
        with allure.step(
            f"Проверка имени актера. Ожидается: '{expected_name}'"
        ):
            self.actor_name.wait_for(state="visible", timeout=5000)
            actual_name = self.actor_name.text_content().strip()
            assert actual_name == expected_name, (
                f"Ошибка! Ожидали имя '{expected_name}', "
                f"но отображается '{actual_name}'"
            )

    def verify_actor_photo_is_visible(self) -> None:
        """Проверить, что фотография актера отображается на странице"""
        with allure.step("Проверка отображения фотографии актера"):
            self.actor_photo.wait_for(state="visible", timeout=5000)
            assert self.actor_photo.is_visible(), (
                "Ошибка! Фотография актера не "
                "отображается на странице"
            )

    def verify_birth_date(self, expected_date: str) -> None:
        """Проверить дату рождения актера, например '24 ноября, 1967'"""
        with allure.step(
            f"Проверка даты рождения. Ожидается: '{expected_date}'"
        ):
            self.birth_block.wait_for(state="visible", timeout=5000)
            actual_text = self.birth_block.text_content().strip()
            actual_text_cleaned = actual_text.replace("\xa0", " ")
            assert expected_date in actual_text_cleaned, (
                f"Ошибка! Ожидали дату '{expected_date}', "
                f"но в блоке даты рождения написано: '{actual_text_cleaned}'"
            )

    def verify_best_movies_are_displayed(self) -> None:
        """Проверить наличие списка лучших фильмов, в которых снимался актер"""
        with allure.step(
            "Проверить наличие списка лучших фильмов в карточке актера"
        ):
            self.best_movies_links.first.wait_for(
                state="visible", timeout=5000
            )
            movies_count = self.best_movies_links.count()
        assert movies_count > 0, (
            "Ошибка! Список лучших фильмов пуст "
            "или не отображается"
        )
