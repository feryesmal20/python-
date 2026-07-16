# برنامه اي بنویسید که یک عدد 5 رقمی را خوانده، ارقام عدد را با فاصله نمایش دهد
num = input("Enter number (5raqami): ")
m = num [::-1]
m=int(m)
if m>9999 and m<=99999 :
    for i in range(0,5):
        p=m%10
        m=m/10
        p=int(p)
        print(p,end=' ')
else :
    print ("5 raqami nis")
 
         