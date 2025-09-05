import allure
import requests
from data import URL_MAIN, URL_CREATE_LISTING, LISTING1, URL_UPDATE, URL_DELETE
from requests_toolbelt import MultipartEncoder


class ListingMethods:
    @allure.step('создание заказа')
    def create_listing(self, token):

        m = MultipartEncoder(fields=LISTING1)
        token = f'Bearer {token}'
        headers = {'Content-Type': m.content_type,
                   'Authorization': token
                   }
        response = requests.post(f"{URL_MAIN}{URL_CREATE_LISTING}", headers=headers, data=m)
        return response.status_code, response.json()


    @allure.step('редактирование объявления')
    def edit_listing(self, token, id, fields):
        token = f'Bearer {token}'
        m = MultipartEncoder(fields=fields)
        headers= {'Content-Type': m.content_type,
                   'Authorization': token
                   }
        response = requests.patch(f"{URL_MAIN}{URL_UPDATE}/{id}", headers=headers, data=m)
        return response.status_code, response.json()

    @allure.step('удаление объявления')
    def delete_listing(self, token, id):
        token = f'Bearer {token}'
        headers= {'Authorization': token
                }
        response = requests.delete(f"{URL_MAIN}{URL_DELETE}/{id}", headers=headers)
        return response.status_code, response.json()