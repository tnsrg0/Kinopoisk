import requests

from config.settings import API_BASE_URL, API_KEY


def test_search_movie_by_name() -> None:
    response = requests.get(
        f"{API_BASE_URL}/v1.5/movie/search",
        headers={"X-API-KEY": API_KEY},
        params={"query": "Интерстеллар"},
        timeout=15,
    )

    assert response.status_code == 200

    data = response.json()
    movies = data["docs"]

    assert any(
        movie.get("name") == "Интерстеллар"
        for movie in movies
    )
