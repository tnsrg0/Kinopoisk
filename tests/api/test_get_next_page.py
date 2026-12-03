import requests
import allure
from config.settings import API_BASE_URL, HEADERS, NEXT_PAGE_CURSOR

@allure.feature("Фильтрация")
@allure.story("Получение следующей страницы")
def test_get_next_page() -> None:
    """ Запрос следующей страницы через параметр next """
    
    with allure.step("Отправка запроса для следующей страницы"):
        response = requests.get(
            f"{API_BASE_URL}/v1.5/movie",
            headers=HEADERS,
            params={
                "isSeries": "true",
                "genres.name": "детектив",
                "totalSeriesLength": "100-120",
                "next": NEXT_PAGE_CURSOR
            },
            timeout=10
        )

    with allure.step("Проверка статус-кода 200 OK"):
        assert response.status_code == 200
        assert "docs" in response.json()
