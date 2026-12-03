import requests
import allure
from config.settings import API_BASE_URL, HEADERS, MOVIE_QUERY

@allure.feature("Поиск")
@allure.story("Поиск фильма по названию")
def test_search_movie_by_title() -> None:
    f""" Отправить запрос с query= {MOVIE_QUERY} """
    
    with allure.step("Отправка GET-запроса на поиск фильма"):
        response = requests.get(
            f"{API_BASE_URL}/v1.5/movie/search",
            headers=HEADERS,
            params={"query": {MOVIE_QUERY},
                    "page": 1,
                    "limit": 10
            },
            timeout=10
        )

    with allure.step("Проверка статус-кода 200 OK"):
        assert response.status_code == 200

    with allure.step("Проверка, что в результатах есть фильм 'Интерстеллар'"):
        data: dict = response.json()
        movies: list = data.get("docs", [])
        assert len(movies) > 0
        
        names = []
        for movie in movies:
            if "name" in movie:
             names.append(movie["name"])
        assert "Интерстеллар" in names
