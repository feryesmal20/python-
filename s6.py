# برنامه اي بنویسید که سه عدد از کاربر گرفته و بزرگترین آن را نمایش دهد . 

num1=input("num1 :")
num2=input("num2 :")
num3=input("num3 :")
num1=int (num1)
num2=int (num2)
num3=int (num3)
numb=0
if num1>=num2 and num1>=num3 :
    numb=num1
elif num2>=num1 and num2>=num3 :
    numb=num2
elif num3>=num1 and num3>=num2 :
    numb=num3  
print("numb :",numb)
