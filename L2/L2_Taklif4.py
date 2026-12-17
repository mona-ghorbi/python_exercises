'''

-------------taklif4---------------------------

'''
# بررسی تعداد حروف نام کاربر 

Name = input('Enter your name :') # mona ghorbi
User_Chars_Number = int(input('How many letters? : ')) #15
Pure_Name = Name.replace(' ', '')
Chars_Numbers = len(Pure_Name)
compare = Chars_Numbers == User_Chars_Number
print(compare,', It has',Chars_Numbers,'letters .') # False , It has 10 letters .
