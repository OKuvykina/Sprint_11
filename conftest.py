import pytest
from methods.create_user import UserMethods
from methods.create_listing import ListingMethods
from data import LOGIN


@pytest.fixture #залогиниться
def login():
    responce = UserMethods().log_in(LOGIN)
    token = responce[1].get('token')
    return token.get('access_token')

@pytest.fixture #залогиниться и получить id
def listing_return_id(login):
    responce = ListingMethods().create_listing(login)

    yield responce[1]['id']
    token = f'Bearer {login}'
    ListingMethods().delete_listing(token, responce[1]['id'])

