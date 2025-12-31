import allure
import requests
from url import UrlAndEndpoint 
from data import Message
from helpers import register_new_courier_and_return_login_password, delete_courier
from conftest import create_courier

class TestCourierAuthorization:
    @allure.step('Авторизация курьера')
    def test_courier_authorization(self, create_courier):
        login_pass = create_courier
        r = requests.post(UrlAndEndpoint.LOGIN_COURIER, data={
            'login': login_pass[0],
            'password': login_pass[1]
        })
        assert r.status_code == 200
        assert Message.LOGIN_COURIER in r.text

    @allure.step('Авторизация курьера без логина')
    def test_courier_authorization_without_login(self, create_courier):
        login_pass = create_courier
        r = requests.post(UrlAndEndpoint.LOGIN_COURIER, data={
            'login': 'nonexistentcourier',
            'password': login_pass[1]
        })
        assert r.status_code == 400
        assert Message.LOGIN_NOT_EXISTING_COURIER == r.text

    @allure.step('Авторизация курьера без пароля')
    def test_courier_autorization_whithout_password(self, create_courier):
        login_pass = create_courier
        r = requests.post(UrlAndEndpoint.LOGIN_COURIER, data={
            'login': login_pass[0],
            'password': ''
        })
        assert r.status_code == 400
        assert Message.LOGIN_COURIER_WITHOUT_DATA == r.text

    @allure.step('Авторизация несуществующего курьера')
    def test_non_existent_courier_autorization(self):
        r = requests.post(UrlAndEndpoint.LOGIN_COURIER, data={
            'login': 'nonexistentcourier',
            'password': 'qwer123'
        })
        assert r.status_code == 404
        assert Message.LOGIN_NOT_EXISTING_COURIER == r.text