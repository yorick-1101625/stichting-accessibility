from os import urandom
from hashlib import sha256

def create_salt():
    return urandom(16)

def create_hash(password, salt):
    password = password.encode('utf-8')
    return sha256(password + salt).hexdigest()



