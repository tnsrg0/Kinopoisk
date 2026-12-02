import requests

from config.settings import API_BASE_URL, API_KEY


def test_search_movie_by_id() -> None:
    movie_id = 258687
    response = requests.get(
        f"{API_BASE_URL}/v1.5/movie/{movie_id}",
        headers={"X-API-KEY": API_KEY},
        timeout=15,
    )

    assert response.status_code == 200

    movie = response.json()

    assert movie["id"] == movie_id
    assert movie["name"] == "Интерстеллар"
