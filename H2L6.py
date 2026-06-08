class users:
    def __init__(self, name, age, id):
        self.name = name   #public atribute
        self._age = age #protected atribute
        self.__id = id   #private atribut,

    def get_id(self):    
        return self.__id  #public method??
    
    def get_age(self):   
        return self._age  #public method??
    
    def _get_age(self)  :  # protected method
        return self.__get_age()

    def __get_age(self):  # private method
        return self._age
    
class driver(users):
    def __init__(self, name, age, level, car_type,id ):
        users.__init__(self, name, age, id)
        self.level = level
        self.car_type = car_type


class customer(users):
    def __init__(self, name, age, number, id):
        users.__init__(self, name, age, id )
        self.number = number

class DriverCustomer(driver, customer):
    def __init__(self, name, age, level, car_type, number,id):
        driver.__init__(self, name, age, level, car_type,id)
        customer.__init__(self, name, age, number,id)

    def info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self._get_age()}")
        print(f"ID: {self.get_id()}") 
        print(f"Level: {self.level}")
        print(f"Car type: {self.car_type}")
        print(f"Phone number: {self.number}")


user = DriverCustomer(
"Ali",
25,
"Gold",
"Chevrolet Cobalt",
"+998901234567",
101
)

user.info()

    