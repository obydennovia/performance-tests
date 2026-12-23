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

# Тело запроса для открытия кредитной карты на ранее созданного пользователя по userId пользователя
open_credit_card_account_payload = {
    "userId": create_user_response_data['user']['id']
}

# Отправка запроса на открытие кредитной карты на ранее созданного пользователя и получение ответа
open_credit_card_account_response = httpx.post("http://localhost:8003/api/v1/accounts/open-credit-card-account",
                                           json=open_credit_card_account_payload)
open_credit_card_account_response_data = open_credit_card_account_response.json()

# Вывод ответа и статус-кода в ответ на запрос об открытии кредитной карты на ранее создании пользователя
print("Open Credit Card response:", open_credit_card_account_response_data)
print("Open Credit Card status code:", open_credit_card_account_response.status_code)
print()

# Отправка запроса на получение сведений о созданной кредитной карте и получение ответа
get_tariff_document_response = httpx.get(
    f"http://localhost:8003/api/v1/documents/tariff-document/"
    f"{open_credit_card_account_response_data['account']['id']}")
get_tariff_document_response_data = get_tariff_document_response.json()

# Вывод ответа и статус-кода в ответ на запрос о получении сведений о созданной кредитной карте
print("Get Tariff Document response:", get_tariff_document_response_data)
print("Get Tariff Document status code:", get_tariff_document_response.status_code)
print()

# Отправка запроса на получение сведений о созданном контракте и получение ответа
get_contract_document_response = httpx.get(
    f"http://localhost:8003/api/v1/documents/contract-document/"
    f"{open_credit_card_account_response_data['account']['id']}")
get_contract_document_response_data = get_contract_document_response.json()

# Вывод ответа и статус-кода в ответ на запрос о получении сведений о созданном контракте
print("Get Contract Document response:", get_contract_document_response_data)
print("Get Contract Document status code:", get_contract_document_response.status_code)
print()