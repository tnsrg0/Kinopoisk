import allure
from playwright.sync_api import Page
from tests.ui.pages.search_page import SearchPage
from tests.ui.pages.movie_page import MovieCardPage
from tests.ui.pages.actor_page import ActorCardPage
from config.settings import (
    MOVIE_QUERY,
    ACTOR_NAME,
    ACTOR_BIRTH_DATE
)


@allure.title("Переход на страницу актера с карточки фильма")
def test_navigate_to_actor_card(page: Page) -> None:
    """Переход на страницу актера с карточки фильма"""

    search_page = SearchPage(page)
    movie_card_page = MovieCardPage(page)
    actor_card_page = ActorCardPage(page)

    with allure.step("Поиск фильма и проверка результатов выдачи"):
        search_page.open()
        search_page.enter_movie_name(MOVIE_QUERY)
        search_page.click_search_button()
        search_page.verify_first_result_should_be(MOVIE_QUERY)

    with allure.step(
        f"Переход на карточку фильма '{MOVIE_QUERY}' "
        "и проверка верного перехода"
    ):
        search_page.click_first_movie_result()
        movie_card_page.verify_page_title_matches(MOVIE_QUERY)

    with allure.step(f"Переход на карточку актера '{ACTOR_NAME}'"):
        movie_card_page.click_actor_by_name(ACTOR_NAME)

    with allure.step("Результат соответсвует запросу"):
        actor_card_page.verify_page_actor_name(ACTOR_NAME)


@allure.title("Проверка информации и фильмографии на странице актера")
def test_verify_actor_card_data(page: Page) -> None:
    """Проверка корректности отображения данных актера
    на его персональной странице
    """
    search_page = SearchPage(page)
    movie_card_page = MovieCardPage(page)
    actor_card_page = ActorCardPage(page)

    with allure.step("Поиск фильма и проверка результатов выдачи"):
        search_page.open()
        search_page.enter_movie_name(MOVIE_QUERY)
        search_page.click_search_button()
        search_page.verify_first_result_should_be(MOVIE_QUERY)

    with allure.step(
        f"Переход на карточку фильма '{MOVIE_QUERY}' "
        "и проверка верного перехода"
    ):
        search_page.click_first_movie_result()
        movie_card_page.verify_page_title_matches(MOVIE_QUERY)

    with allure.step(f"Переход на карточку актера '{ACTOR_NAME}'"):
        movie_card_page.click_actor_by_name(ACTOR_NAME)

    with allure.step("Проверить наличие фотографии актера"):
        actor_card_page.verify_actor_photo_is_visible()

    with allure.step("Проверить отображение имени актера"):
        actor_card_page.verify_page_actor_name(ACTOR_NAME)

    with allure.step("Проверить отображение даты рождения"):
        actor_card_page.verify_birth_date(ACTOR_BIRTH_DATE)

    with allure.step("Проверить наличие списка лучших фильмов с актером"):
        actor_card_page.verify_best_movies_are_displayed()
