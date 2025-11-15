from model.user_model import get_user

def login(username, password):
    user = get_user(username, password)
    return user is not None
