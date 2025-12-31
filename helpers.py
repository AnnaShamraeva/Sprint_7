import allure
import requests
import random
import string
from url import UrlAndEndpoint

# @staticmethod — это декоратор в Python, который позволяет определить метод внутри класса, 
# но при этом не связывать его с экземпляром класса или самим классом. 
# Это означает, что вы можете вызывать этот метод напрямую через класс, не создавая объект этого класса.
# При работе с API или фреймворками может потребоваться создавать тестовые данные, 
# и такие статические методы могут быть частью вспомогательных классов для генерации этих данных.

@staticmethod 
# метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string 

# генерируем логин, пароль и имя курьера
def generate_data(): 
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    return login, password, first_name

# собираем тело запроса
def generate_data_payload():
    login, password, first_name = generate_data()
    payload = {
        "login": login,
        "password": password,
        "firstname": first_name
    }
    return payload

@allure.step("Генерация логина, пароля и имени для курьера")
# метод регистрации нового курьера возвращает список из логина и пароля
# если регистрация не удалась, возвращает пустой список
def register_new_courier_and_return_login_password():
    # создаём список, чтобы метод мог его вернуть
    login_pass = []
    payload = generate_data_payload()
    response = requests.post(UrlAndEndpoint.CREATE_COURIER, data=payload)
    # если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
    if response.status_code == 201:
        login_pass.append(payload['login'])
        login_pass.append(payload['password'])
        login_pass.append(payload['firstname'])
    return login_pass  # возвращаем список

@allure.step("Удаление курьера")
def delete_courier(login, password):
    response_post = requests.post(UrlAndEndpoint.LOGIN_COURIER, data = {
        'login': login,
        'password': password
    })
    courier_id = response_post.json()['id']
    requests.delete(f'{UrlAndEndpoint.DELETE_COURIER}{courier_id}')
