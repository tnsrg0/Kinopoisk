import requests
import allure
from config.settings import API_BASE_URL, HEADERS

@allure.feature("Фильтрация")
@allure.story("Фильтрация сериалов по жанру и количеству серий")
def test_filter_series() -> None:
    """ Поиск детективных сериалов от 100 до 120 серий """
    
    with allure.step("Отправка GET-запроса с фильтрами"):
        response = requests.get(
            f"{API_BASE_URL}/v1.5/movie",
            headers=HEADERS,
            params={
                "isSeries": "true",
                "genres.name": "детектив",
                "totalSeriesLength": "100-120"
            },
            timeout=10
        )

    with allure.step("Проверка статус-кода 200 OK"):
        assert response.status_code == 200

    with allure.step("Проверка соответствия результатов фильтрам"):
        data: dict = response.json()
        movies: list = data.get("docs", [])
        assert len(movies) > 0
        
        for movie in movies:
            assert movie.get("isSeries") is True
