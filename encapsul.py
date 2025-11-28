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
    

# phone1=Phone("iphone",15,65677700)
# print(phone1._price)
# print(phone1.__dict__)


class Smarphone(Phone):
    def __init__(self, brand, modle, price,gb):
        super().__init__(brand, modle, price)
        self.gb=gb

phone1=Phone("iphone",15,65677700)
smart=Smarphone("vivo",24,45000,64)
print(phone1.full_name())
print(smart.full_name())