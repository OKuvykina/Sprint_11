import random
import string

# метод возвращает словарь из случайно сгенерированных параметров логин, пароль, firstname
class RandomGenerateUserData:

    def register_new_user_and_return_login_password(self):
    # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for i in range(length))
            return random_string

    # генерируем email, пароль и имя пользователя
        email = generate_random_string(6) + '@mail.ru'
        password = generate_random_string(10)

        # собираем тело запроса
        if True:
            payload = {
            "email": email,
            "password": password,
            "submitPassword": password,
            }

        return  payload