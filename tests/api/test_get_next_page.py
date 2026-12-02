import requests

from config.settings import API_BASE_URL, API_KEY


def test_detective_series_next_page() -> None:
    response = requests.get(
        f"{API_BASE_URL}/v1.4/movie",
        headers={"X-API-KEY": API_KEY},
        params={
            "isSeries": "true",
            "genres.name": "детектив",
        },
        timeout=15,
    )

    assert response.status_code == 200

    next = response.json()["next"]

    next_response = requests.get(
        f"{API_BASE_URL}/v1.4/movie",
        headers={"X-API-KEY": API_KEY},
        timeout=15,
    )

    assert next_response.status_code == 200

    next_data = next_response.json()
    assert len(next_data["docs"]) > 0
