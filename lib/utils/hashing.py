from hashlib import sha256
import random
import string


def create_salt(length=12):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))


def create_hash(password, salt):
    pw = (password + salt).encode('utf-8')
    return sha256(pw).hexdigest()
