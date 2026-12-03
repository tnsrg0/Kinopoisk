import requests
import allure
from config.settings import API_BASE_URL, HEADERS, MOVIE_ID

@allure.feature("Карточка фильма")
@allure.story("Получение фильма по ID")
def test_get_movie_by_id() -> None:
    """ Получить данные фильма по ID """
    
    with allure.step(f"Отправка GET-запроса для фильма с ID {MOVIE_ID}"):
        response = requests.get(
            f"{API_BASE_URL}/v1.5/movie/{MOVIE_ID}",
            headers=HEADERS,
            timeout=10
        )

    with allure.step("Проверка статус-кода 200 OK"):
        assert response.status_code == 200

    with allure.step("Проверка, что ID в ответе совпадает с запрошенным"):
        data: dict = response.json()
        assert data.get("id") == MOVIE_ID
