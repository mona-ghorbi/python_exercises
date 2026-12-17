# -*- coding: utf-8 -*-
"""
Created on Thu Dec 10 00:24:08 2026

@author: seven
"""

def validate_username(username):
    if len(username)>=4:
        return True
    else:
        return False
    
def validate_password(password):
    if len(password)>=8:
        return True
    else:
        return False