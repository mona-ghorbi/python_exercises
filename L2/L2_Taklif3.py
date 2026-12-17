'''

-------------taklif3---------------------------

'''
# محاسبه قیمت محصول با درصد تخفیف دلخواه

product_name = input('Enter the Product Name : ') # smart phone
Price = float(input('Enter the Price : ')) # 100
Discount =float( input('Enter Discount Percentage (0-100) : ')) #20
Product_Name = product_name.upper()
Product_Name = Product_Name.replace(' ','')
Off_Price = Price-((Price*Discount/100))
print('The Final Price Of',Product_Name,'is',Off_Price,'$ .') # The Final Price Of SMARTPHONE is 80.0 $ .

