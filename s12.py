#برنامه اي بنویسید که ضرایب یک معادله درجه 2 را خوانده، ریشه هاي آن را محاسبه 
#کرده و نمایش دهد

#ax^2+bx+c
import math
a=input("a :")
b=input("b :")
c=input("c :")
a=int(a)
b=int(b)
c=int(c)
d=(b**2)-(4*a*c)

if d==0:
    x=(-1*b)/(2*a)
    print(" x =",x)
elif d>0 :
    x=((-1*b)+math.sqrt(d) )/(2*a)
    y=((-1*b)-math.sqrt(d) )/(2*a)
    print(" x =",x)
    print(" y =",y)
elif d<0:
    print ("rishe nadarad")
    