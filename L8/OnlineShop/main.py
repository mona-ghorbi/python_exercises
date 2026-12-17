# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 23:05:37 2026

@author: seven
"""
#-----Session 8----Taklif 3----ساخت پکیج فروشگاه آنلاین----------------------

from utils import welcome
from products.price import calculate_price
from payment.checkout import checkout

def main():
    name = 'Ali'
    product_price = 50000
    quantity = 3
    percent = 10
    
    welcome(name)
    print(f"Product price: {product_price}")
    print(f"Quantity: {quantity}")
    total_price = calculate_price(product_price, quantity)
    print(f"Total price: {total_price}")
    print(f"Discount: {percent}%")
    final_price = checkout(product_price, quantity, percent)
    print(f"Final price: {final_price:.0f}")
    
    
    
    
    
if __name__ == "__main__":
    main()    