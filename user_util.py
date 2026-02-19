import random
import string
import re
from datetime import datetime


class UserUtil:

    @staticmethod
    def generate_user_id():
        year = str(datetime.now().year)[-2:]
        random_digits = ''.join(random.choices(string.digits, k=7))
        return int(year + random_digits)

    @staticmethod
    def generate_password():
        uppercase = random.choice(string.ascii_uppercase)
        lowercase = random.choice(string.ascii_lowercase)
        digit = random.choice(string.digits)
        special = random.choice("!@#$%^&*")

        other_chars = ''.join(random.choices(
            string.ascii_letters + string.digits + "!@#$%^&*",
            k=4
        ))

        password_list = list(uppercase + lowercase + digit + special + other_chars)
        random.shuffle(password_list)

        return ''.join(password_list)

    @staticmethod
    def is_strong_password(password):
        if len(password) < 8:
            return False

        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(c in "!@#$%^&*" for c in password)

        return has_upper and has_lower and has_digit and has_special

    @staticmethod
    def generate_email(name, surname, domain):
        return f"{name.lower()}.{surname.lower()}@{domain}"

    @staticmethod
    def validate_email(email):
        pattern = r'^[a-z]+\.[a-z]+@[a-z]+\.[a-z]+$'
        return re.match(pattern, email) is not None
