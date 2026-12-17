# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 23:10:44 2026

@author: seven
"""

from products.price import calculate_price
from products.discount import apply_discount

def checkout(price, quantity, percent):
    initial_price = calculate_price(price, quantity)
    discount_amount = apply_discount(price, percent)
    discount_price_quantity = quantity * discount_amount
    final_price = initial_price - discount_price_quantity
    return final_price
    