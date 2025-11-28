# simple list
# square=[]
# for i in range(1,11):
#     square.append(i**2)

# print(square)
# # list comph
# squares=[i**2 for i in range(1,11)]
# print(squares)

# negative=[-i for i in range(1,11)]
# print(negative)

# this is list comph
# name=['qaisar','ali ','khan']
# a=[name[0] for name in name]
# print(a)

# #  this is simple list
# name=['qaisar','ali ','khan']
# newlsit=[]
# for name in name:
#     newlsit.append(name[0])

# print(newlsit)

# this is simple list
# def reverse(a):
#     element=[]
#     for i in a:
#         element.append(i[::-1])
#     return element
# words=['abc','def','ghi']
# print(reverse(words))

# # this is list compher
# def recversestr(l):
#     return[name[::-1] for name in l]
# print(recversestr(['abc','def','ghi']))

# number=list(range(1,11))
# num=[]
# for i in number:
#     if i%2==0:
#         num.append(i)

# print(num)

# nums=[i for i in number if i%2==0]
# print(nums)

# odd=[i for i in range(1,11) if i%2 !=0]
# print(odd)


# num=[1,2,3,4,5,6,7,8,9,10]
# newlist=[]
# for i in num:
#     if i %2==0:
#         newlist.append(i*2)

#     else:
#         newlist.append(-i)

# print(newlist)

# nums=[i*2 if (i%2==0) else -i for i in num]
# print(nums)

# l=[[1,2,3],[1,2,3],[1,2,3]]
# print(l)
# a=[[i for i in range(1,4)] for j  in range(3)]
# print(a)


# below is dictionary comph
square={f" the square of {num} is ":num**2 for num  in range(1,11)}
print(square)
for k,v in square.items():
    print(f"{k}: {v}")
