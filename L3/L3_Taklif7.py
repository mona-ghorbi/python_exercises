# -*- coding: utf-8 -*-
"""
Created on Tue Oct 27 17:13:13 2026

@author: seven
"""

#----------Taklif7-----------پروژه کوچک : ثبت سفارش فروشگاه----------------

customer_name = input("What's your name?: ").strip().title()
product_name = input("Enter the name of a product: ").strip().title()
product_code = input("Enter the product code: ").strip()
product_price =float( input("Enter the price of the product: "))
numbers = int(input("How many do you order?: "))
discount_code = input("Enter the discount code: ").strip().upper()
orders ={}
orders.update({
                "Customer_Name":customer_name,
                "Product_Name":product_name,
                "Product_Code":product_code,
                "Product_Price":product_code,
                "Numbers":numbers,
                "Discount_code":discount_code,               
               })
total_cost = product_price*numbers
if discount_code == "VIP":
    final_cost = total_cost*0.85
   
print(orders)
print(f"Total cost is: {final_cost}$")
answer = input("Confirm order?(yes/no): ").strip().lower()
if answer == "yes":
    print("Order registered")
    

