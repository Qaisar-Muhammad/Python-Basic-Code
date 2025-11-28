# without enumurate function
name=["ali","qaisar","asad"]
# pos=0
# for name in name:
#     print(f"{pos}: {name}")
#     pos+=1

# with enumurate function 
# for pos,name in enumerate(name):
#     print(f"{pos} ---->{name}")
    # pos+=1

# study about map function 
# number=[1,2,3,4]
# def square(a):
#     return a**2
# sq=list(map(square,number))
# print(sq)

# number=[1,2,3,4]
# def square(a):
#     return a**2
# below with lambda function 
# sq=list(map(lambda a:a**2 ,number))
# print(sq)


#with list comph
# number=[1,2,3,4]
# a=[i**2 for i in number]
# print(a)

# about filter function
# def is_even(a):
#     return a%2==0
# number=[1,2,3,4,5,6,7,8,9,8,9,89,87]
# ev=list(filter(is_even,number))
# print(ev)


# with lambda function
# even=list(filter(lambda a:a%2==0,number))
# print(even)

# topic about iterator
# a=[1,2,3,45,56,78,899]
# for i in a:
#     print(i)

# how loop works 
# a=[1,2,3,45,56,78,899]
# iter=iter(a)
# print(next(iter))
# print(next(iter))
# print(next(iter))
# print(next(iter))

# this is zip function
# user_id=["user1","user","user3"]
# name=["qaisar","muhammad","ali khan"]
# a=list(zip(user_id,name))
# print(a)
# a=dict(zip(user_id,name))
# print(a)
# print(zip(user_id,name))
      
# a=[(1,2),(3,4),(5,6),(7,8)]
# l1,l2=list(zip(*a))
# print(list(l1))
# print(list(l2))

# l1=[1,3,5,7]
# l2=[2,4,6,8]

# newlsit=[]
# for pair in zip(l1,l2):
#     newlsit.append(max(pair))

# print(newlsit)

# l1=[1,3,5,7]
# l2=[2,4,6,8]
# def average(l1,l2):
#     averages=[]
#     for paor in zip(l1,l2):
#         averages.append(sum(paor)/len(paor))
#     return averages
# # print(zip(average))
# print(average([1,2,3,4],[5,6,7,8]))

# this is many of list for fingding the averge
# def average(*args):
#     averages=[]
#     for paor in zip(*args)
#         averages.append(sum(paor)/len(paor))
#     return averages
# print(zip(average))
# print(average([1,2,3,4],[5,6,7,8]))

# number1=[2,4,5,6,8]
# print(all([i%2==0 for i in number1]))
# print(any([i%2==0 for i in number1]))

#about genrater 
def num(n):
    for i in range(1,n+1):
        yield(i)
for number in num(10):
    print(number)



