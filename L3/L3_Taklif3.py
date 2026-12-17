
#--------------Taklif3------------تمرین 3-------------------------------

a =[10,20,30]
b = [40,50]

print('a is:',a)
print('b is:',b)
a.append(b)
print(f'a.append(b) has {len(a)} itmes: {a}')
a =[10,20,30]
a.extend(b)
print(f'a.extend(b) has {len(a)} itmes: {a}')

#زیرا append کل لیست b را به عنوان یک المان از نوع لیست به آخر لیست a اضافه می کند اما دستور extend المان های داخل لیست b را به انتهای لیست a اضافه می کند