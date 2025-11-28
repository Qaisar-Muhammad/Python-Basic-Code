"""
print("i am qaisar")#simple program
a=29
b=37
c=a+b
print(c)
class demo:
    a=39
obj=demo()
print(demo.a)
"""

# #variable #find the area of cicle
# a=3.14
# print(a*33*33)#PYTHON take memory for value not variacle name
# a=100
# print("a :",id(a))

# b=1000
# print("b :",id(b))
# name,age,salary="qaisar",38,384395
# print(name,age,salary)

# a=47
# del a
# a="wdwd"
# b=223


#import keyword
#print("keywords are:",keyword.kwlist) #for showing the all keywords

# a=34
# print(type(a))


# def square(num):
#     print(num*num)

# square(3)
# square(78)

# print(bin(34))
# print(pow(2,3,3))
# num=343434.3443232232334
# print(round(num,2))
# print(abs(-263))
# print(abs(263+2j)) #it will find the complex number

# import builtins  #it shows it bulitines function
# print(dir(builtins))


# a=30
# print(isinstance(a,int)) check it is true or false
# below are range data type
# print(list(range(1,11,2))) range data type
# print(list(range(1,11,3)))
# print(list(range(1,11,4)))
# print(list(range(1,11,5)))
# print(list(range(1,11,6)))
# print(list(range(1,11,10)))
# print(list(range(1,11,11)))
# print(list(range(1,11,12)))
# print(int(True))
# print(int(False))

#member ship operator "in","not in"
# a="qaisar"
# print("qa" in a)
# print("ai" in a)
# print("aq"  not in a) #all it's ckecks from start with sequence wises


# group=["ali","saad","ahmad"]
# name=input("enter a name:")
# if name in group:
#     print(f"{name} is present")
# else:
#     print("not present")    


# a=100
# b=100
# print(a is b) #"is" operator check the id number of value
# a=24
# b=23
# print(a is not b)
# kg=input("enter a yes or no ")
# marks=int (input("enter a marks"))
# if kg=='yes' and marks>70:
#     print("you are selected for interviw")
# else:
#     print("not selected")    

# a={"name":"qaisar","age":34}
# for key,value in a.items():
#         print(f"{key}:{value}")

# print(len(a))

# a=[("name","qaisar"),("age",45)]
# print(dict(a))
# for i in a :
#     print(i)

# my=[3,2,1,4,5]
# result=sorted(my)[2:]
# print(result)
# num=10
# num=num*2
# num+=num-5
# print(num)
# def greater():
#     print("hello")

# print(None +1)
# import matplotlib.pyplot as plt
import calendar
yy=2025
mm=7
print(calendar.month(yy,mm))