import requests
import allure
from config.settings import API_BASE_URL, HEADERS, ACTOR_ID

@allure.feature("Персоны")
@allure.story("Получение информации об актере")
def test_get_actor_info() -> None:
    """ Проверка полей карточки актера """

    with allure.step(f"Отправка GET-запроса для актера с ID {ACTOR_ID}"):
        response = requests.get(
            f"{API_BASE_URL}/v1.5/person/{ACTOR_ID}",
            headers=HEADERS,
            timeout=10
        )

    with allure.step("Проверка статус-кода 200 OK"):
        assert response.status_code == 200

    with allure.step("Проверка обязательных полей в ответе"):
        data: dict = response.json()
        assert data.get("name") == "Мэттью Макконахи"
        assert "photo" in data
        assert "age" in data
        assert "movies" in data
        assert isinstance(data["movies"], list)
