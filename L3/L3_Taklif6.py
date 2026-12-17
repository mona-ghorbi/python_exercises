# -*- coding: utf-8 -*-
"""
Created on Tue Oct 27 15:43:37 2026

@author: seven
"""

#--------Taklif6-------سیستم اعتبارسنجی کد تخفیف-----------------------
product_name = input('name mahsool?:').strip().title()
product_price = float(input('gheymate mahsool?:'))
discount_code = input('code takhfif:').upper()
if discount_code =="PYTHON20":
    new_price = product_price*0.8
else:
    new_price = product_price
print(f'gheymate nahaee mahsool {product_name} hast:{new_price}$')




'''
if discount_code =="PYTHON20":
    product_price = product_price*0.8
print(product_price)

'''


