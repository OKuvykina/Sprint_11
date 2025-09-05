import allure
from data import LOGIN
from methods.create_user import UserMethods
from helpers import RandomGenerateUserData


class TestCreateUser:
    @allure.title('Тест на регистрацию нового пользователя')
    @allure.description('Успешная регистрация нового пользователя с уникальным email \
    код = 201')
    def test_create_user_success(self):
        create_user = UserMethods()
        data_user = RandomGenerateUserData().register_new_user_and_return_login_password()
        status_code,  response_context = create_user.registration_user(data_user)
        assert status_code == 201 and response_context['user'] != '', \
            (f'Status is {status_code} and context is {response_context}')

    @allure.title('Тест пользователь уже существует')
    @allure.description('пользователь не создан \
    код ошибки = 400, \
    "message": "Почта уже используется"')
    def test_create_user_already_create_failed(self):
        create_user = UserMethods()
        status_code,  response_context = create_user.registration_user(LOGIN)
        assert status_code ==400 and response_context == {"message": "Почта уже используется", 'statusCode': 400} , \
            (f'context is {response_context}')


    @allure.title('Тест на успешную авторизацию пользователя')
    @allure.description('успешная авторизация пользователя \
    код = 201')
    def test_login_user_success(self):
        authorization_user = UserMethods()
        status_code,  response_context = authorization_user.log_in(LOGIN)
        assert status_code == 201 and response_context['user'] != '', \
            (f'Status is {status_code} and context is {response_context}')
