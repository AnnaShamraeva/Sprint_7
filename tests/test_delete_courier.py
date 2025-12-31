import allure
import requests
from url import UrlAndEndpoint 
from data import Message
from helpers import *

class TestDeleteCourier:
    @allure.step('Удаление существующего курьера')
    def test_delete_courier(self):
        login_pass = register_new_courier_and_return_login_password()
        r = requests.post(UrlAndEndpoint.LOGIN_COURIER, data = {
            'login': login_pass[0],
            'password': login_pass[1]
        })
        courier_id = r.json()['id']
        r_delete = requests.delete(f'{UrlAndEndpoint.DELETE_COURIER}{courier_id}')
        assert r_delete.status_code == 200
        assert Message.DELETE_COURIER == r_delete.text

    @allure.step('Удаление курьера без id')
    def test_delete_courier_whithout_id(self):
        r = requests.delete(UrlAndEndpoint.DELETE_COURIER)  
        assert r.status_code == 404
        assert Message.DELETE_NOT_EXISTING_COURIER == r.text

    @allure.step('Удаление неуществующего курьера')
    def test_delete_not_existing_courier(self):
        login_pass = register_new_courier_and_return_login_password()
        r = requests.post(UrlAndEndpoint.LOGIN_COURIER, data = {
            'login': login_pass[0],
            'password': login_pass[1]
        })
        courier_id = 000000
        r_delete = requests.delete(f'{UrlAndEndpoint.DELETE_COURIER}{courier_id}')
        assert r_delete.status_code == 404
        assert Message.DELETE_NOT_EXISTING_COURIER == r_delete.text