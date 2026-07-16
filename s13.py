# - برنامه اي بنویسید که عددي را خوانده، بزرگترین رقم آن را نمایش دهد.

num=input("enter number:")
s=0
for i in num :
    i=int(i)
    if i>s :
        s=i
print (s)        