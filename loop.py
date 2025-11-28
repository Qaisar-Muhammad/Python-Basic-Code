#while loop
# i=1
# while i<=10:
#     print(i,"hello word")
#     i=i+1


# j=0
# for j in range(10):
#     print("hello world")



# how to sum number in range form like 1 to 50 

# total=0
# i=1
# while i<=50:
#     total=total+i
#     i=i+1
# print(total)



# n=int(input("enter a number :"))
# total=0
# i=1
# while i<=n:
#     total=total+i
#     i=i+1
# print(total)



# exercise

# n=input("enter a number :")
# total=0
# i=0
# while i < len(n):
#     total +=int(n[i])
#     i=i+1
# print(total)


#exercise
#charter count

# name=input("enter a name :")
# i=0
# while i < len (name):
#     print(f"{name[i]} : {name.count(name[i])}" )
#     i=i+1

# name=input("enter a name :")
# temp=""
# i=0
# while i < len (name):
#     if name[i] not in temp:
#       temp+=name[i]
#       print(f"{name[i]} : {name.count(name[i])}" )
#     i=i+1

#infinite loop
# i=0
# while i <=10:
#     print("hello world")


#for loop it used range dfunction
# for i in range(20):
#     print(i,"hello world!") 

# exercise sum of number from 1 to 10
# total=0
# for i in range(1,11):
#     total +=i

# print(total)    

# n=int(input("enter a number :"))
# total=0
# for i in range(1,n+1):
#     total +=i

# print(total) 


#exercise
# total=0
# n=input("enter a number :")
# for i in range (0,len(n)):
#     total+=int(n[i])

# print(total)
# char count
# name =input("enter a name :")
# temp=""
# for i in range(0,len(name)):
#     if name[i] not in temp:  
#       print(f"{name[i]} : {name.count(name[i])}")
#       temp+=name[i]


#break and continue statement 
# for i in range (1,10):
#     if i==5:
#         break
#     print (i)


# for i in range (1,10):
#     if i==5:
#         continue
#     print (i)

i=1
n=2
while i <=10:
    print(n," * " ,i," = ",n*i)
    i=i+1