#- برنامه اي بنویسید که حقوق کارمندي را خوانده، بیمه و مالیات و باقیمانده حقوق او را محاسبه 
#کرده، نمایش دهد. بیمه و مالیات به ترتیب 7 و 10 درصد حقوق می باشند

salary=int(input("salary :"))
b=(salary*7)/100
m=(salary*10)/100
print("insurance:",b)
print("tax:",m)
salary=salary-(b+m)
print("Remaining salary :",salary)