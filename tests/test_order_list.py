import allure
import requests
from url import UrlAndEndpoint 
from data import Message, Users

class TestOrderList:
    @allure.step('Получить Список заказов')
    def test_order_list(self):
        r = requests.get(UrlAndEndpoint.ORDER_LIST)
        assert r.status_code == 200
        assert Message.LIST_OF_ORDERS in r.text
