# -*- coding: utf-8 -*-
"""
Created on Thu Dec 10 00:18:33 2026

@author: seven
"""

from messages import welcome
from users.registration import register
from reports.report import show_report

def main():
    print(welcome())
    username = input("Enter a username: ").strip()
    password = input("Enter a password: ")
    result = register(username, password)
    if result:
        status = 'Successful'
    else:
        status = "Unsuccessful"
    show_report(username, status)
        
    
    
    
    
if __name__ == "__main__":
    main()