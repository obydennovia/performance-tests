from clients.http.client import HTTPClient
from httpx import Response, Client
from typing import TypedDict

class CreateUserRequest(TypedDict):
    """
    Структура данных для создания нового пользователя
    """
    email: str
    lastName: str
    firstName: str
    middleName: str
    phoneNumber: str

class UsersGatewayHTTPClient(HTTPClient):
    """
    Клиент для взаимодействия с /api/v1/users сервиса http-gateway
    """
    def get_user_api(self, user_id: str):
        """
        Получить данные пользователя по его user_id

        :param user_id: Идентификатор пользователя
        :return: Ответ от сервера (объект httpx.Response)
        """
        return self.get(f"/api/v1/users{user_id}")

    def create_user_api(self, request) -> Response:
        """
        Создание нового пользователя

        :param request: Словарь с данными нового пользователя
        :return: Ответ от сервера (объект httpx.Response)
        """
        return self.post("/api/v1/users", json=request)

