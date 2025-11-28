# this is single level inheretence
# class Phone:
#     def __init__(self,brand,modle,price):
#         self.brand=brand
#         self.modle=modle
#         self._price=price

#     def make_a_call(self,phone_number):
#         # self.phone_number=phone_number
#         print(f"calling{phone_number} ------")

#     def full_name(self):
#         return f"brand is {self.brand} and modle is {self.modle}"
    
# class Smarphone(Phone):
#     def __init__(self, brand, modle, price,gb):
#         super().__init__(brand, modle, price)
#         self.gb=gb

# phone1=Phone("iphone",15,65677700)
# smart=Smarphone("vivo",24,45000,64)
# print(phone1.full_name())
# print(smart.full_name())
# print(smart.gb)

# below is multlievel inheritenve
class Phone:
    def __init__(self,brand,modle,price):
        self.brand=brand
        self.modle=modle
        self._price=price

    def make_a_call(self,phone_number):
        # self.phone_number=phone_number
        print(f"calling{phone_number} ------")

    def full_name(self):
        return f"brand is {self.brand} and modle is {self.modle}"
    
class Smarphone(Phone):
    def __init__(self, brand, modle, price,gb):
        super().__init__(brand, modle, price)
        self.gb=gb

class bluephone(Smarphone):
    def __init__(self, brand, modle, price, gb,ssd):
        super().__init__(brand, modle, price, gb)
        self.ssd=ssd

# phone1=Phone("iphone",15,65677700)
smart=Smarphone("vivo",24,45000,64)
b1=bluephone("hp laptop ",830,71000,64,256)
# print(phone1.full_name())
print(smart.full_name())
print(smart.gb)
print(b1.full_name())
print(b1.ssd)

print(help(smart))
print(b1.full_name())

