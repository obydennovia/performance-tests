import os

import httpx
#
# response = httpx.get("https://jsonplaceholder.typicode.com/todos/1")
# print(response.status_code)  # 200
# print(response.json())       # {'userId': 1, 'id': 1, 'title': 'delectus aut autem', 'completed': False}
#
# data = {
#     "title": "New task",
#     "completed": False,
#     "userId": 1
# }
# response = httpx.post("https://jsonplaceholder.typicode.com/todos")
# print(response.status_code)  # 200
# print(response.json())       # {'userId': 1, 'id': 1, 'title': 'delectus aut autem', 'completed': False}
#
# headers = {"Authorization": "Bearer my_secret_token"}
# response = httpx.get("https://httpbin.org/get", headers=headers)
# print(response.json())  # Заголовки включены в ответ
# print(response.request.headers)
# print(response.headers)
#
# params = {
#     "userId": 1
# }
# response = httpx.get("https://jsonplaceholder.typicode.com/todos", params=params)
# print(response.status_code)  # 200
# print(response.json())       # {'userId': 1, 'id': 1, 'title': 'delectus aut autem', 'completed': False}
#
# files = {"file": ("example.txt", open("example.txt", "rb"))}
# response = httpx.post("https://httpbin.org/post", files=files)
# print(response.status_code)  # 200
# print(response.json())  # Заголовки включены в ответ
#
# with httpx.Client(
#     base_url="https://jsonplaceholder.typicode.com",
#     headers={"Authorization": "Bearer my_secret_token"},
# ) as clients:
#     response1 = clients.get("/todos/1")
#     response2 = clients.get("/todos/2")
# print(response1.json())
# print(response1.request.headers)
# print(response2.json())
# print(response2.request.headers)
#
# try:
#     response = httpx.get("https://jsonplaceholder.typicode.com/invalid-url")
#     response.raise_for_status()
# except httpx.HTTPStatusError as e:
#     print(f"Ошибка запроса: {e}")

try:
    response = httpx.get("https://httpbin.org/delay/5", timeout=5)
    print(response.status_code)
except httpx.ReadTimeout as e:
    print(f"Лимит времени превышен: {e}")