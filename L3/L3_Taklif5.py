# -*- coding: utf-8 -*-
"""
Created on Tue Oct 27 14:21:03 2026

@author: seven
"""

#-------------Taklif5--------مدیریت اطلاعات دانشجو با دیکشنری----------------

student = {"name":"Ali","age":20,"city":"Tehran","score":17}
print(student["name"],student["score"])
student.update({"age": 21})
student.update({"university":"UT"})
student.update({"city":"Shiraz"})
phone = student.get("phone")
if phone is None:
    print('phone Not Found')
# zarf = student.get('phone','Not found')
print(student.keys())
print(student.values())
print(student)


