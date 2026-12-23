import httpx
import time

# Тело запроса для создания пользователя
create_user_payload = {
    "email": f"user.{time.time()}@example.com",
    "lastName": "string",
    "firstName": "string",
    "middleName": "string",
    "phoneNumber": "string"
}

# Отправка запроса на создание пользователя и получение ответа
create_user_response = httpx.post("http://localhost:8003/api/v1/users", json=create_user_payload)
create_user_response_data = create_user_response.json()

# Вывод ответа и статус-кода в ответ на запрос о создании пользователя
print("Create user response:", create_user_response_data)
print("Status Code:", create_user_response.status_code)
print()

# # Отладочный код - расскомментировать при необходимости
# # Отправка запроса на получение сведений о созданом пользователе и получение ответа
# get_user_response = httpx.get(f"http://localhost:8003/api/v1/users/{create_user_response_data['user']['id']}")
# get_user_response_data = get_user_response.json()
#
# # Вывод ответа и статус-кода в ответ на запрос о получении сведений о созданном пользователе
# print("Get user response:", get_user_response_data)
# print("Status Code:", get_user_response.status_code)
# print()

# Тело запроса для открытия депозита на ранее созданного пользователя по userId пользователя
open_deposite_account_payload = {
    "userId": f"{create_user_response_data['user']['id']}"
}

# Отправка запроса на открытие депозита на ранее созданного пользователя и получение ответа
open_deposit_account_response = httpx.post("http://localhost:8003/api/v1/accounts/open-deposit-account",
                                           json=open_deposite_account_payload)
open_deposit_account_response_data = open_deposit_account_response.json()

# Вывод ответа и статус-кода в ответ на запрос об открытии депозита на ранее создании пользователя
print("Open Deposite Account response:", open_deposit_account_response_data)
print("Status Code:", open_deposit_account_response.status_code)
print()