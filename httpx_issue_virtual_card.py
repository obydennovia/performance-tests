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

# Тело запроса для открытия дебетового счета на ранее созданного пользователя по userId пользователя
open_debit_card_account_payload = {
    "userId": create_user_response_data['user']['id']
}

# Отправка запроса на открытие дебетового счета на ранее созданного пользователя и получение ответа
open_debit_card_account_response = httpx.post("http://localhost:8003/api/v1/accounts/open-debit-card-account",
                                           json=open_debit_card_account_payload)
open_debit_card_account_response_data = open_debit_card_account_response.json()

# Вывод ответа и статус-кода в ответ на запрос об открытии дебетового счета на ранее создании пользователя
print("Open Deposite Account response:", open_debit_card_account_response_data)
print("Status Code:", open_debit_card_account_response.status_code)
print()

# Тело запроса для открытия виртуальной карты на ранее созданного пользователя по userId пользователя
issue_virtual_card_payload = {
    "userId": create_user_response_data['user']['id'],
    "accountId": open_debit_card_account_response_data['account']['id']
}

# Отправка запроса на открытие виртуальной карты на ранее созданного пользователя и получение ответа
issue_virtual_card_response = httpx.post("http://localhost:8003/api/v1/cards/issue-virtual-card",
                                           json=issue_virtual_card_payload)
issue_virtual_card_response_data = issue_virtual_card_response.json()

# Вывод ответа и статус-кода в ответ на запрос об открытии виртуальной карты на ранее создании пользователя
print("Open Virtual Card response:", issue_virtual_card_response_data)
print("Status Code:", issue_virtual_card_response.status_code)
print()