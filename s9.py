#رنامه اي بنویسید که مختصات دو نقطه را از کاربر دریافت کرده و فاصله بین دو نقطه را 
#نمایش دهد
import math


x1 = float(input("x point one :"))
y1 = float(input("y point one :"))

x2 = float(input("x point two :"))
y2 = float(input("y point two :"))

m = math.sqrt ((x2 - x1)**2 + (y2 - y1)**2)

print("The distance between two points: ", m)