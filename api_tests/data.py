import uuid

def generate_comment():
    return f"I want to spell {uuid.uuid4()}"

login_body = {
    "username": "emilys",
    "password": "emilyspass"
}

MAX_RESPONSE_TIME = 1500