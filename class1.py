# class computer:
#     def __init__(self,name,generation):
#         self.name=name
#         self.generation=generation

#     def show(self):
#         print("laptop detail is :" ,self.name,self.generation)

# com=computer("hp","i5")
# print(com)
# com.show()


# class computer:
#     def __init__(self, name, generation):
#         self.name = name
#         self.generation = generation

#     def show(self):
#         print("laptop detail is:", self.name, self.generation)

# com = computer("hp", "i5")
# print(com)        # Will print object info like <__main__.computer object at ...>
# com.show()        # This will print the actual details

# class Person:
#     def __init__(self,name,age,salary):
#         print('initied method is called')
#         self.name=name
#         self.age=age
#         self.salary=salary

# p1=Person("qaisar",34,69697)
# print(p1.name)
# print(p1.age)
# print(p1.salary)



# class Person:
#     def __init__(self,name,lname,age,salary):
#         print('initied method is called')
#         # Person.countinstance+=1
#         self.name=name
#         self.lname=lname
#         self.age=age
#         self.salary=salary

#     @classmethod
#     def from_string(cls,string):
#         name,lname,age=string.split(',')
#         return cls(name,lname,int(age))
#     @classmethod
#     def countofclass(cls):
#         return f"you have created {cls.countofclass} instance of {cls.__name__}"
        
#     def fullname(self):
#         print(f"{self.name}  {self.lname}")
#     def discount(self,num):
#         offerprice=(num/100)*self.salary
#         return self.salary -offerprice
# p1=Person("qaisar","ali",34,100000)
# # p1.fullname()
# # print(p1.discount(10))
# # print(Person.countofclass())
# p2=Person("ali,khan,45,67800")
# print(p2.from_string())


class Person:
    def __init__(self, name, lname, age, salary=0):
        print('initied method is called')
        self.name = name
        self.lname = lname
        self.age = age
        self.salary = salary

    @classmethod
    def from_string(cls, string):
        name, lname, age = string.split(',')
        return cls(name, lname, int(age))  # Convert age to int

    @classmethod
    def countofclass(cls):
        return f"You have created {cls.countofclass} instance of {cls.__name__}"
    @staticmethod
    def hello():
        print("static is called")  
    def fullname(self):
        print(f"{self.name}  {self.lname}")

    def discount(self, num):
        offerprice = (num / 100) * self.salary
        return self.salary - offerprice

# p1 = Person("qaisar", "ali", 34, 100000)
# p2 = Person("ali", "khan", 45, 79800)

# Correct usage:
p3 = Person.from_string("John,Doe,30")
p3.hello()
# print(p3.fullname())

