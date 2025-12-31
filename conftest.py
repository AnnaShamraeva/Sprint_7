import pytest
from selenium import webdriver
from helpers import register_new_courier_and_return_login_password, delete_courier
from url import UrlAndEndpoint


@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Google()
    driver.get(UrlAndEndpoint.SITE_URL)
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def create_courier():
    login_pass = register_new_courier_and_return_login_password()
    yield login_pass
    delete_courier(login_pass[0], login_pass[1])



    


