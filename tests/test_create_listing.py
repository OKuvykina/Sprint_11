import allure
from data import LISTING1, LISTING2, FAKE_ID
from methods.create_listing import ListingMethods


class TestCreateOrder:
    @allure.title('Тест на проверку создания объявления авторизованным пользователем')
    @allure.description('успешное создание объявления авторизованным пользователем \
    код = 201')
    def test_create_listing_autorization_success(self, login):

        create_listing = ListingMethods()
        status_code, response_context = create_listing.create_listing(login)
        assert status_code == 201 and response_context.get('user') != '', \
                 (f'Status is {status_code} and context is {response_context}')

    @allure.title('Тест на проверку редактирования объявления авторизованным пользователем')
    @allure.description('успешное редактирования заказа авторизованным пользователем с ингредиентами, код = 201')

    def test_edit_listing_success(self, login, listing_return_id):
        edit_listing = ListingMethods()
        status_code,  response_context = edit_listing.edit_listing(login, listing_return_id, LISTING1)
        assert status_code == 200 and response_context.get('name') != '', \
            (f'Status is {status_code} and context is {response_context}')

    @allure.title('Тест на проверку редактирования объявления авторизованным не тем пользователем')
    @allure.description('ошибка редактирования заказа авторизованным  не тем пользователем , код = 401,'
                        'Оффер не найден или у вас нет прав на его редактирование')

    def test_edit_listing_failed(self, login):
        edit_listing = ListingMethods()
        status_code,  response_context = edit_listing.edit_listing(login, FAKE_ID, LISTING2)
        assert status_code == 401 and response_context == {'message': 'Оффер не найден или у вас нет прав на его редактирование',
                                                           'error': 'Unauthorized', 'statusCode': 401}, \
            (f'Status is {status_code} and context is {response_context}')

    def test_delete_listing_success(self, login, listing_return_id):
        delete_listing = ListingMethods()
        status_code,  response_context = delete_listing.delete_listing(login, listing_return_id)
        assert status_code == 200, (f'Status is {status_code}')
