import requests

from config.settings import API_BASE_URL, API_KEY


def test_search_movie_by_name() -> None:
    response = requests.get(
        f"{API_BASE_URL}/v1.5/movie",
        headers={"X-API-KEY": API_KEY},
        params={
            "isSeries": "true",
            "genres.name": "детектив",
            "totalSeriesLength": "100-120"
        },
        timeout=15,
    )

    assert response.status_code == 200

    data = response.json()
    movies = data["docs"]

    assert len(movies) > 0
    for movie in movies:
        assert movie["isSeries"] is True

