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
create_user_response = httpx.post(
    "http://localhost:8003/api/v1/users",
    json=create_user_payload)
create_user_response_data = create_user_response.json()

# Вывод ответа и статус-кода в ответ на запрос о создании пользователя
print("Create User response:", create_user_response_data)
print("Create User status code:", create_user_response.status_code)
print()

# Тело запроса для открытия кредитной карты на ранее созданного пользователя по userId пользователя
open_credit_card_account_payload = {
    "userId": create_user_response_data['user']['id']
}

# Отправка запроса на открытие кредитной карты на ранее созданного пользователя и получение ответа
open_credit_card_account_response = httpx.post(
    "http://localhost:8003/api/v1/accounts/open-credit-card-account",
    json=open_credit_card_account_payload)
open_credit_card_account_response_data = open_credit_card_account_response.json()

# Вывод ответа и статус-кода в ответ на запрос об открытии кредитной карты на ранее созданного пользователя
print("Open Credit Card response:", open_credit_card_account_response_data)
print("Open Credit Card status code:", open_credit_card_account_response.status_code)
print()

# Тело запроса для совершения операции покупки по ранее открытой кредитной карте
make_purchase_operation_payload = {
    "status": "IN_PROGRESS",
    "amount": 77.99,
    "cardId": open_credit_card_account_response_data['account']['cards'][0]['id'],
    "accountId": open_credit_card_account_response_data['account']['id'],
    "category": "taxi"
}

# Отправка запроса на совершение операции покупки по ранее открытой кредитной карте
make_purchase_operation_response = httpx.post(
    "http://localhost:8003/api/v1/operations/make-purchase-operation",
    json=make_purchase_operation_payload)
make_purchase_operation_response_data = make_purchase_operation_response.json()

# Вывод ответа и статус-кода в ответ на запрос о совершении покупки по ранее открытой кредитной карте
print("Make Purchase Operation response:", make_purchase_operation_response_data)
print("Make Purchase Operation status code:", make_purchase_operation_response.status_code)
print()

# Отправка запроса на получение чека по совершении покупки по ранее созданной кредитной карте и получение ответа
get_operation_receipt_response = httpx.get(
    f"http://localhost:8003/api/v1/operations/operation-receipt/"
    f"{make_purchase_operation_response_data['operation']['id']}")
get_operation_receipt_response_data = get_operation_receipt_response.json()

# Вывод ответа и статус-кода в ответ на запрос о совершении покупки по ранее созданной кредитной карте
print("Get Operation Receipt response:", get_operation_receipt_response_data)
print("Get Operation Receipt status code:", get_operation_receipt_response.status_code)
print()
