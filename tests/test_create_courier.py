import pytest
import allure
import requests
from url import UrlAndEndpoint 
from data import Message
from helpers import *



class TestCreateCourier:

    @allure.step('Успешное создание курьера POST /api/v1/courier')
    def test_create_courier(self):
        login, password, first_name = generate_data()
        payload = {
            'login': login,
            'password': password,
            'first_name': first_name
        }
        r=requests.post(UrlAndEndpoint.CREATE_COURIER, data = payload)
        assert r.status_code == 201
        assert Message.CREATE_COUNTER == r.text
        delete_courier(login, password)

    @allure.step('Создание курьера без заданного логина или пароля')
    @pytest.mark.parametrize('field', ['login', 'password'])
    def test_create_courier_whithout_login_or_password(self, field):
        payload = generate_data_payload()
        del payload[field]
        r = requests.post(UrlAndEndpoint.CREATE_COURIER, data = payload)
        assert r.status_code == 400
        assert Message.CREATE_COUNTER_WITHOUT_LOGIN == r.text

    @allure.step('Создание двух одинаковых курьеров')
    def test_create_two_identical_couriers(self):
        data = register_new_courier_and_return_login_password()
        r = requests.post(UrlAndEndpoint.CREATE_COURIER, data = {
            'login': data[0],
            'password': data[1],
            'first_name': data[2]
        })
        assert r.status_code == 409
        assert Message.CREATE_EXISTING_COUNTER == r.text




    