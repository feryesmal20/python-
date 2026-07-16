#مساحت چند ضلعی 
#طول ضلع l
# تعداد اضلاع n

import math
n=input("n : ")
l=input("l : ")
n=int (n)
l=int(l)
a= (n*(l**2))  /  (4+ math.tan (3.14/n)) 
print("area :",a)