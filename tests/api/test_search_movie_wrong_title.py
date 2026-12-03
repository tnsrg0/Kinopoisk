import requests
import allure
from config.settings import API_BASE_URL, HEADERS

@allure.feature("Поиск")
@allure.story("Негативный поиск")
def test_search_movie_wrong_title() -> None:
    """ Поиск несуществующего фильма """
    
    with allure.step("Отправка запроса с некорректным названием"):
        response = requests.get(
            f"{API_BASE_URL}/v1.5/movie/search",
            headers=HEADERS,
            params={"query": "НесуществующийФильм12345"},
            timeout=10
        )

    with allure.step("Проверка статус-кода 200 OK и пустого списка"):
        assert response.status_code == 200
        data: dict = response.json()
        movies: list = data.get("docs", [])
        assert len(movies) == 0
