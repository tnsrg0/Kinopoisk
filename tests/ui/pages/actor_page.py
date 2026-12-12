import allure
from playwright.sync_api import Page


class ActorCardPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        
        self.actor_name = page.locator("h1[class^='styles_primaryName']")

    def verify_page_actor_name(self, actor_name: str) -> None:
        """Проверить имя актера на открывшейся странице"""
        with allure.step("Результат соответствует запросу"):
            self.actor_name.wait_for(state="visible", timeout=5000)
            actual_title = self.actor_name.text_content().strip()
            
            assert actual_title == actor_name, (
                f"Ошибка! Ожидали карточку актера '{actor_name}', но открылась '{actual_title}'"
            )
