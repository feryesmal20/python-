# برنامه اي بنویسید که یک عدد دو رقمی را خوانده، حاصل رقم اول به توان رقم دوم و رقم 
#دوم به توان رقم اول را نمایش دهد

num = input("Enter number (2raqami ab): ")
num =int(num)
a=int(num/10)
b=num%10
n1=a**b
n2=b**a
print("a^b :",n1)
print("b^a :",n2)

