# price=1000000
# good_credict=True
# if good_credict:
#     down_pyment=0.1*price
# else:
#     down_pyment=0.2*price

# print(f"down payment :{down_pyment}")

# name="qaisar"
# if len(name) < 3:
#     print("name must be at least 3 characters")
# elif len(name)> 50 :
#     print("name of char is must be less then 50 char")

# else:
#     print("name looks good") 

# x = frozenset({"apple", "banana", "cherry"})
# print(x)

# a=[10,20,30,40]
# b=bytes(a)
# print(b)

# x = memoryview(bytes(5))
# print(x)

# for x in range(4):
#     for y in range(3):
#         print(f"{x} ,{y}")



# all about list 

# count=[5,2,3,2,2]
# for i in count:
#     print('x'*i)

# a=[2,43,446,66,777,88]
# max_value=a[0]
# for i in a:
#     if i > max_value:
#         max_value=i
# print(max_value)


# def num(l):
#     l.reverse()
#     return l
# number=[1,2,3,4,5,6,7]
# print(num(number))

# def num(l):
#     return l[::-1]
# number=[1,2,3,4,5,6,7]
# print(num(number))


# def reverse(a):
#     element=[]
#     for i in a:
#         element.append(i[::-1])
#     return element
# words=['abc','def','ghi']
# print(reverse(words))

# def filteroddeven(l):
#     odd_item=[]
#     even_item=[]
#     for i in l:
#         if i%2==0:
#             even_item.append(i)
#         else:
#             odd_item.append(i)
#     output=[even_item,odd_item]
#     return output

# lis=[1,2,3,4,5,6,7,8,9]
# print(filteroddeven(lis))

# def common(l1,l2):
#     output=[]
#     for i in l1:
#         for i in l2:
#             output.append(i)
#         return output
    
# print(common([1,2,3,4,5,6],[1,2,5]))


# def countlist(l):
#     count=0
#     for i in l:
#         if type(i)==list:
#             count+=1
#     return count
# maxi=[1,23,[3,4,],[3,5,67,8,98,456]]
# print(countlist(maxi))


# def cubefinder(n):
#     cubes={}
#     for i in range(1,n+1):
#         cubes[i]=i**3
#     return cubes

# print(cubefinder(10))


# def wordscounter(s):
#     counts={}
#     for char in s:
#         counts[char]=s.count(char)
#     return counts

# print(wordscounter("qaisar muhammad"))


user={}
name=input("enter your name :")
age=input("enter your age :")
salary=input("enter your salary :")
user['name']=name
user['age']=age
user['salary']=salary
print(user)

