"""4 - برنامه اي بنویسید که یک عدد را از کاربر گرفته و مشخص کند که آیا عدد گرفته شده 
اول است یا خیر؟ ( ار عددي بر یک عددِ کوچتر یا مساوي نصف خودش به جز یک بخش پذیر 
باشد، اول نیست.)"""

num=int(input("number:"))
t=-1
n=0
y=0
if num<=1:
    n=1
elif num==2 :
    y=1
elif num>2:
    for i in range(2,num-1):
        t=(num%i)
        if t==0 :
            n=1
        elif t!=0 :
            y=1

if n==1:
    print("add aval nis")
elif y==1:
    print("add aval hast")

            