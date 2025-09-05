import allure
import requests
from data import URL_MAIN, URL_AUTHORIZATION, URL_REGISTRATION

class UserMethods:
    @allure.step('регистрация пользователя')
    def registration_user(self, params):
        response = requests.post(f"{URL_MAIN}{URL_REGISTRATION}", json=params)
        return response.status_code, response.json()

    @allure.step('авторизация пользователя')
    def log_in(self, params):
        response = requests.post(f"{URL_MAIN}{URL_AUTHORIZATION}", json=params)
        return response.status_code, response.json()
