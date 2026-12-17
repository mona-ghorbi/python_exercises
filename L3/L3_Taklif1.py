# -*- coding: utf-8 -*-
"""
Created on Tue Oct 27 13:21:57 2026

@author: seven
"""

#-------Taklif1--------- بررسی اطلاعات ورودی -------------------------


user_str = input('Enter a string: ')

onlydigits = user_str.isdigit()
onlyletters = user_str.isalpha()
alphanumeric = user_str.isalnum()
uppercase = user_str.isupper()
if len(user_str)>8:
    length = True
else:
    length = False


print('Only digits:',onlydigits)
print('Only letters:',onlyletters)
print('Alphanumeric:',alphanumeric)
print('Alphanumeric:',uppercase)
print('Length>8:',length)





