import requests
from api_tests import config

def post_login(login_body):
    return requests.post(
        config.BASE_URL + config.LOGIN_PATH,
        json=login_body
    )

def get_auth_me(headers):
    return requests.get(
        config.BASE_URL + config.AUTH_ME_PATH,
        headers=headers
    )

def post_comment(comment_body):
    return requests.post(
        config.BASE_URL + config.ADD_COMMENT_PATH,
        json=comment_body
    )

def get_product():
    return requests.get(
        config.BASE_URL + config.PRODUCT_PATH
    )

def get_post():
    return requests.get(
        config.BASE_URL + config.POST_PATH
    )