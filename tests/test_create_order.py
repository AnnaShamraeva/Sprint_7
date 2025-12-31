import pytest
import allure
import requests
from url import UrlAndEndpoint 
from data import Message, Users
from helpers import *

class TestDoOrder:
    @allure.step('Сделать заказ самоката указав один из цветов — BLACK или GREY,  оба цвета, не указав цвет')
    @pytest.mark.parametrize('color', [['BLACK'], ['GRAY'], ['BLACK', 'GRAY'], []])
    def test_do_order(self, color):
        payload=Users.user_one
        payload['color']=color
        r = requests.post(UrlAndEndpoint.CREATE_ORDER, json=payload)
        assert r.status_code == 201
        assert Message.CREATE_ORDER in r.text