"""
برنامه اي بنویسید که سه عدد را از کاربر گرفته و آن ها را به ترتیب صعودي در خروجی  
چاپ کند."""

print("enter 3 number:")
a=int(input())
b=int(input())
c=int(input())
x=(a,b,c)
m=sorted(x)
print(m)