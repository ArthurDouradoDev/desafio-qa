from uuid import uuid4

def user_generator():
    user_info = {
        "userName": f"{uuid4()}",
        "password": "Aa1234567@"
    }

    return user_info