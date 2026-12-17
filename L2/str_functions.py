
# String Methods


"""
Note: All string methods returns new values. They do not change the original string.

"""
""" capitalize() --------------------------------------------------

Converts the first character to upper case

"""
Introduction = 'my name is mona'
New_Introduction = Introduction.capitalize()
print(New_Introduction) # My name is mona
# فقط حرف اول کلمه اول را به حروف بزرگ تبدیل می کند.

print(50*'*')

""" casefold() ---------------------------------------------------

Converts string into lower case

""" 
Introduction = 'My Name is MONA'
New_Introduction = Introduction.casefold()
print(New_Introduction) # my name is mona
# تمام حروف جمله را به حرف کوچک تبدیل می کند.

print(50*'*')

""" center() ---------------------------------------------------

Returns a centered string

""" 
Full_Name = 'Mona Ghorbi'
New_Full_Name = Full_Name.center(17,'*')
print(New_Full_Name) # ***Mona Ghorbi***
# رشته را با کاراکتر داده شده به اندازه طولی که داده ایم در می آورد بطوریکه رشته وسط قرار بگیرد  

print(50*'*')

""" count() ---------------------------------------------------

Returns the number of times a specified value occurs in a string

""" 
Introduction = 'my name is mona'
m = Introduction.count('m')
print(m,'ta m dare') # 3 ta m dare
# تعداد حرف داده شده را در رشته می شمارد و عدد برمی گرداند. 

print(50*'*')

""" encode() ---------------------------------------------------

Returns an encoded version of the string

""" 
Introduction = 'my name is mona'
New_Introduction = Introduction.encode()
print(New_Introduction) # b'my name is mona'
# رشته داده شده را بر اساس انکدینگ داده شده که پیش فرض UTF8 است انکد می کند.

print(50*'*')

""" endswith() ---------------------------------------------------

Returns true if the string ends with the specified value

""" 
Introduction = 'my name is mona'
END = Introduction.endswith('.')
print(END) # False
#اگر رشته با کاراکتر داده شده پایان یابد True برمی گرداند و اگر پایان جمله حرف متفاوتی از آنچه داده شده باشد False بر می گرداند.

print(50*'*')

""" expandtabs() ---------------------------------------------------

Sets the tab size of the string

""" 
Full_Name = 'M\to\tn\ta Ghorbi'
New_Full_Name = Full_Name.expandtabs(4)
print(New_Full_Name) # M   o   n   a Ghorbi
# در رشته داده شده هر جا تب وجود داشته باشد به اندازه عدد داده شده فاصله می اندازه.

print(50*'*')

""" find() ---------------------------------------------------

Searches the string for a specified value and returns the position of where it was found

""" 
Introduction = 'my name is mona'
n = Introduction.find('n')
print('n index is :',n) # n index is : 3
print('j index is :', Introduction.find('j')) # j index is : -1
#کاراکتر داده شده را در رشته جستجو می کند و اگر پیدا کرد ایندکس اولین آن را برمی گرداند و اگر پیدا نکرد -1 برمی گرداند.

print(50*'*')

""" format() ---------------------------------------------------

Formats specified values in a string

""" 
Introduction = 'my name is {name}'
New_Introduction = Introduction.format(name = 'Mona')
print(New_Introduction) # my name is Mona
age = ' {name} is {age} years old'
print(age.format(name = 'Mona', age = 43)) #  Mona is 43 years old
# یک متغیر را در یک رشته جایگذاری می کند.

print(50*'*')

""" format_map() ---------------------------------------------------

Formats specified values from a dictionary in a string

""" 
dictionary = {'name':'Mona','age':43}
Introduction = 'my name is {name} and I am {age} years old.'
New_Introduction = Introduction.format_map(dictionary)
print(New_Introduction) # my name is Mona and I am 43 years old.
# متغیرها را از روی دیکشنری که تعریف می کنیم روی رشته جایگزین می کند

print(50*'*')

""" index() ---------------------------------------------------

Searches the string for a specified value and returns the position of where it was found

""" 
Introduction = 'my name is mona'
m = Introduction.index('mona')
print('mona index is :',m) # mona index is : 11
j = Introduction.index('j')
print(j) # ValueError: substring not found
# اگر مقدار داده شده در رشته وجود داشته باشد ایندکس آن را بر می گرداند، در غیر این صورت خطا می دهد. 

print(50*'*')

""" isalnum() ---------------------------------------------------

Returns True if all characters in the string are alphanumeric

""" 
Introduction = 'my name is mona'
num = Introduction.isalnum()
print(num) # False
Card_No = '123456789'
print(Card_No.isalnum()) # True
mycode = 'mona123'
print(mycode.isalnum()) #True
# اگر تمام کاراکترهای رشته حرف یا عددی باشد (alphanumeric) مقدار True برمی گرداند، در غیر اینصورت مقدار False می دهد. 

print(50*'*')

""" isalpha() ---------------------------------------------------

Returns True if all characters in the string are in the alphabet

""" 
Introduction = 'my name is mona'
alpha = Introduction.isalpha()
print(alpha) # False
Introduction = 'mynameismona'
alpha = Introduction.isalpha()
print(alpha) # True
# اگر تمام کاراکترهای رشته حرفی باشد مقدار True برمی گرداند، در غیر اینصورت مقدار False می دهد. 

print(50*'*')

""" isascii() ---------------------------------------------------

Returns True if all characters in the string are ascii characters

""" 
Introduction = 'my name is mona'
asci = Introduction.isascii()
print(asci) # True
Introduction = 'my name i$ mona'
noasci = Introduction.isalpha()
print(noasci) # False
# اگر تمام کاراکترهای رشته اسکی باشد مقدار True برمی گرداند، در غیر اینصورت مقدار False می دهد. 

print(50*'*')

""" isdecimal() ---------------------------------------------------

Returns True if all characters in the string are decimals

""" 
Introduction = 'my name is mona'
deci = Introduction.isdecimal()
print(deci) # False
Card_No = '1234'
deci = Card_No.isdecimal()
print(deci) # True
mycode = 'mona123'
print(mycode.isdecimal()) # False
mycode = '12.5'
print(mycode.isdecimal()) #False
# اگر تمام کاراکترهای رشته اعداد ده دهی باشد مقدار True برمی گرداند، در غیر اینصورت مقدار False می دهد. 

print(50*'*')

""" isdigit() ---------------------------------------------------

Returns True if all characters in the string are digits

""" 
Introduction = 'my name is mona'
digit = Introduction.isdigit()
print(digit) # False
Card_No = '1234'
digit = Card_No.isdigit()
print(digit) # True
mycode = 'mona123'
print(mycode.isdigit()) # False
mycode = '12.5'
print(mycode.isdigit()) # False
# اگر تمام کاراکترهای رشته رقم باشد مقدار True برمی گرداند، در غیر اینصورت مقدار False می دهد. 

print(50*'*')

""" isidentifier() ---------------------------------------------------

Returns True if the string is an identifier

""" 
Introduction = 'my name is mona'
iden = Introduction.isidentifier()
print(iden) # False
mycode = 'mona_123'
print(mycode.isidentifier()) # True
mycode = '123_mona'
print(mycode.isidentifier()) # False
# اگر رشته از قوانین identifier پیروی کند True برمی گرداند.

print(50*'*')

""" islower() ---------------------------------------------------

Returns True if all characters in the string are lower case

""" 
Introduction = 'my name is mona'
lower = Introduction.islower()
print(lower) # True
Introduction = 'My name is Mona'
lower = Introduction.islower()
print(lower) # False
my_code = 'mona123'
print(my_code.islower()) # True
# اگر تمام حروف کلمات رشته حروف کوچک باشند، True برمی گرداند.

print(50*'*')

""" isnumeric() ---------------------------------------------------

Returns True if all characters in the string are numeric

""" 
Introduction = 'my name is mona'
num = Introduction.isnumeric()
print(num) # False
age = '43.5'
print(age.isnumeric()) # False
my_code = '⁴'
print(my_code.isnumeric()) # True
my_code = 'Ⅵ' 
print(my_code.isnumeric()) # True
code = '1/2'
print(code.isnumeric()) # False
# اگر تمام کاراکترهای رشته ارزش عددی داشته باشند، (اعداد ده دهی، رومی، کسری، توان و ...)True برمی گرداند.

print(50*'*')

""" isprintable() ---------------------------------------------------

Returns True if all characters in the string are printable

""" 
Introduction = 'my name is mona'
printable = Introduction.isprintable()
print(printable) # True
Introduction = 'my name is mona\n'
printable = Introduction.isprintable()
print(printable) # False
# اگر تمام کاراکترهای رشته قابل چاپ باشند (شامل کارکترهای کنترلی غیر قابل چاپ نباشند)True برمی گرداند.

print(50*'*')

""" isspace() ---------------------------------------------------

Returns True if all characters in the string are whitespaces

""" 
Introduction = 'my name is mona'
space = Introduction.isspace()
print(space) # False
Introduction = '      '
space = Introduction.isspace()
print(space) # True
# اگر تمام کاراکترهای رشته فقط space باشند، True برمی گرداند.

print(50*'*')

""" istitle() ---------------------------------------------------

Returns True if the string follows the rules of a title

""" 
Introduction = 'my name is mona'
title = Introduction.istitle()
print(title) # False
Introduction = 'My Name Is Mona'
title = Introduction.istitle()
print(title) # True
# اگر رشته قوانین تیتر بودن (Title) را رعایت کرده باشد، بعنی حرف اول هر کلمه حرف بزرگ باشد، True برمی گرداند.

print(50*'*')

""" isupper() ---------------------------------------------------

Returns True if all characters in the string are upper case

""" 
Introduction = 'my name is mona'
upper = Introduction.isupper()
print(upper) # False
Introduction = 'MY NAME IS MONA'
upper = Introduction.isupper()
print(upper) # True
Introduction = 'I AM 43 YEARS OLD'
upper = Introduction.isupper()
print(upper) # True
# اگر تمام حروف کلمات رشته حروف بزگ باشد، True برمی گرداند.

print(50*'*')


""" join() ---------------------------------------------------

Returns True if all characters in the string are upper caseConverts the elements of an iterable into a string

""" 
words = ('My','name','is','Mona')
statement = " ".join(words)
print(statement) # My name is Mona
# تمام کلمات موجود در آرایه را با کاراکتر داده شده کنار هم قرار می دهد.

print(50*'*')

""" ljust() ---------------------------------------------------

Returns a left justified version of the string

""" 
Introduction = 'Mona'
New_Introduction = Introduction.ljust(15)
print(New_Introduction,'is my name.') # Mona            is my name.
# رشته را چپ چین می کند و تا رسیدن به طول داده شده کاراکتر space قرار می دهد.

print(50*'*')

""" lower() ---------------------------------------------------

Converts a string into lower case

""" 
Introduction = 'My name is Mona'
New_Introduction = Introduction.lower()
print(New_Introduction) # my name is mona
# تمام حروف رشته را تبدیل به حروف کوچک می کند.

print(50*'*')


""" lstrip() ---------------------------------------------------

Returns a left trim version of the string

""" 
Introduction = '    My name is Mona    '
New_Introduction = Introduction.lstrip()
print(New_Introduction) # My name is Mona  
# تمام فاصله های سمت چپ رشته را حذف می کند.

print(50*'*')

""" maketrans() ---------------------------------------------------

Returns a translation table to be used in translations

""" 
st = 'This is an apple '
New_st= st.maketrans('this','that')
print(New_st) # {116: 116, 104: 104, 105: 97, 115: 116} 
# این متد یک جدول ترجمه(translation table) را برمی گرداند که از آن در ترجمه ها استفاده می شود.

print(50*'*')

""" partition() ---------------------------------------------------

Returns a tuple where the string is parted into three parts

""" 
Introduction = 'My name is Mona and I am 43 years old'
Introduction_Partition = Introduction.partition('Mona')
print(Introduction_Partition) # ('My name is ', 'Mona', ' and I am 43 years old') 
# متن را بر اساس کلمه ی جستجو، به سه قسمت تقسیم می کند.

print(50*'*')

""" replace() ---------------------------------------------------

Returns a string where a specified value is replaced with a specified value

""" 
st = 'This is an apple '
New_st= st.replace('apple', 'orange')
print(New_st) # This is an orange 
# یک مقدار مشخص شده را جایگزین یک مقدار مشخص شده در رشته می کند.

print(50*'*')

""" rfind() ---------------------------------------------------

Searches the string for a specified value and returns the last position of where it was found

""" 
Introduction = 'My name is Mona and I am 43 years old'
find_m = Introduction.rfind('m')
print(find_m) # 23 
# یک مقدار مشخص شده را در رشته جستجو می کند و محل آخرین محل قرار گرفتن مقدار در رشته را بر می گرداند.

print(50*'*')

""" rindex() ---------------------------------------------------

Searches the string for a specified value and returns the last position of where it was found

""" 
Introduction = 'My name is Mona and I am 43 years old'
find_m = Introduction.rindex('m')
print(find_m) # 23 
# یک مقدار مشخص شده را در رشته جستجو می کند و ایندکس آخرین محل قرار گرفتن مقدار در رشته را بر می گرداند.

print(50*'*')

""" rjust() ---------------------------------------------------

Returns a right justified version of the string

""" 
Introduction = 'Mona'
New_Introduction = Introduction.rjust(20)
print('My name is',New_Introduction,) # My name is                 Mona 
# رشته را راست چین می کند و تا رسیدن به طول داده شده کاراکتر space در سمت چپش قرار می دهد.

print(50*'*')


""" rpartition() ---------------------------------------------------

Returns a tuple where the string is parted into three parts

""" 
Introduction = 'My name is Mona and programming is my favorite job'
Introduction_Partition = Introduction.rpartition('is')
print(Introduction_Partition) # ('My name is Mona and programming ', 'is', ' my favorite job')
# رشته را با توجه به کلمه داده شده به 3 بخش تقسیم می کند ، از ابتدا تا آخرین کلمه مشابه، خود کلمه و از کلمه به بعد تا آخر رشته.

print(50*'*')


""" rsplit() ---------------------------------------------------

Splits the string at the specified separator, and returns a list

""" 
my_list = 'Mona,Rosha,Nima,Nazi'
my_list = my_list.rsplit(',',2)
print(my_list) # ['Mona,Rosha', 'Nima', 'Nazi']
# رشته را به تعداد داده شده از سمت راست جدا و به یک لیست تبدیل می کند و از کاراکتر داده شده به عنوان جدا کننده استفاده می کند.

print(50*'*')

""" rstrip() ---------------------------------------------------

Returns a right trim version of the string

""" 
Introduction = '    My name is Mona    '
New_Introduction = Introduction.rstrip()
print(New_Introduction) #     My name is Mona  
# تمام فاصله های سمت راست رشته را حذف می کند.

print(50*'*')

""" split() ---------------------------------------------------

Splits the string at the specified separator, and returns a list

""" 
my_list = 'Mona,Rosha,Nima,Nazi'
my_list = my_list.split(',',2)
print(my_list) # ['Mona', 'Rosha', 'Nima,Nazi']
# رشته را به تعداد داده شده از سمت چپ جدا و به یک لیست تبدیل می کند و از کاراکتر داده شده به عنوان جدا کننده استفاده می کند.

print(50*'*')

""" splitlines() ---------------------------------------------------

Splits the string at line breaks and returns a list

""" 
Introduction = 'My name is Mona \n I am 43 years old'
New_Introduction = Introduction.splitlines()
print(New_Introduction) # ['My name is Mona ', ' I am 43 years old']
# رشته را از جاییکه اینتر زده شده است جدا می کند و یک لیست بر می گرداند.

print(50*'*')



""" startswith() ---------------------------------------------------

Returns true if the string starts with the specified value

""" 
Introduction = 'My name is Mona and I am 43 years old'
Start = Introduction.startswith('My')
print(Start) # True
Introduction = 'My name is Mona and I am 43 years old'
Start = Introduction.startswith('Your')
print(Start) # False
# بررسی می کند که آیا رشته با پارامتر داده شده شروع می شود یا خیر در صورت مثبت بودن جواب True بر می گرداند.

print(50*'*')

""" strip() ---------------------------------------------------

Returns a trimmed version of the string

""" 
Introduction = '    My name is Mona    '
New_Introduction = Introduction.strip()
print(New_Introduction) # My name is Mona 
# تمام فاصله های سمت چپ و راست رشته را حذف می کند.

print(50*'*')

""" swapcase() ---------------------------------------------------

Swaps cases, lower case becomes upper case and vice versa

""" 
Introduction = 'My name is Mona'
New_Introduction = Introduction.swapcase()
print(New_Introduction) # mY NAME IS mONA
# کوچک یا بزرگ بودن حروف رشته داده شده را برعکس می کند. اگر حرف کوچک است آن را بزرک و اگر بزرگ است آن را کوچک می کند.

print(50*'*')

""" title() ---------------------------------------------------

Converts the first character of each word to upper case

""" 
Introduction = 'my name is mona'
New_Introduction = Introduction.title()
print(New_Introduction) # My Name Is Mona
# حرف اول کلمات رشته را بزرگ می کند و به اصلاح آن را title می کند.

print(50*'*')

""" translate() ---------------------------------------------------

Returns a translated string

""" 
My_Dict = {83: 80}
Introduction = 'My name is Sona'
New_Introduction = Introduction.translate(My_Dict)
print(New_Introduction) # My name is Pona
# کاراکترهای رشته را با مقادیر داده شده در دیکشنری جایگزین می کند. دیکشنری باید از کد اسکی استفاده کرده باشد . 
print(50*'*')

""" upper() ---------------------------------------------------

Converts a string into upper case

""" 
Introduction = 'my name is mona'
New_Introduction = Introduction.upper()
print(New_Introduction) # MY NAME IS MONA
# تمام حروف رشته را به حروف بزرگ تبدیل می کند. 
print(50*'*')

""" zfill() ---------------------------------------------------

Fills the string with a specified number of 0 values at the beginning

""" 
Name = 'Mona'
New_Name = Name.zfill(20)
print(New_Name) # 0000000000000000Mona
# ابتدای رشته را تا رسیدن اندازه کل رشته به طول داده شده صفر قرار می دهد.
print(50*'*')



