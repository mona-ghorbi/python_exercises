# -*- coding: utf-8 -*-
"""
Created on Thu Dec 10 00:24:24 2026

@author: seven
"""

from users.validation import validate_username
from users.validation import validate_password

def register(username, password):
    username_flag = True
    password_flag = True
    if validate_username(username) :
        print("Username: Valid")
    else:      
        print("Username: Invalid")
        username_flag = False
    if validate_password(password):
        print("Password: Valid")
    else:      
        print("Password: Invalid")
        password_flag = False
    if username_flag and password_flag:
        return True
    else:
        return False