import random
import string


def generate_email():
    return f"juliabryukhanova33{random.randint(100, 999)}@yandex.ru"


def generate_password(length):
    alphabet = string.ascii_letters + string.digits
    return ''.join(random.choice(alphabet) for _ in range(length))
