import requests
import allure
from config.settings import API_BASE_URL, HEADERS

@allure.feature("Карточка фильма")
@allure.story("Негативный поиск по ID")
def test_get_movie_wrong_id() -> None:
    """ Подставить некорректный текстовый ID """
    
    with allure.step("Отправка запроса с ID 'abc123'"):
        response = requests.get(
            f"{API_BASE_URL}/v1.5/movie/abc123",
            headers=HEADERS,
            timeout=10
        )

    with allure.step("Проверка статус-кода 400"):
        assert response.status_code == 400
