#superclass for employees
class Employee:
    def __init__(self, name, number):
        self.__name = name
        self.__number = number

    #mutator methods
    def set_name(self, name):
        self.__name = name

    def set_number(self, number):
        self.__number = number

    #accesor methods
    def get_name(self):
        return self.__name

    def get_number(self):
        return self.__number

#subclass for production workers
class ProductionWorker(Employee):
    def __init__(self, name, number, shift, pay_rate):
        Employee.__init__(self, name, number)
        self.__shift = shift
        self.__pay_rate = pay_rate

    #mutator methods
    def set_shift(self, shift):
        self.__shift = shift

    def set_pay_rate(self, pay_rate):
        self.__pay_rate = pay_rate

    #accesor methods
    def get_shift(self):
        return self.__shift

    def get_pay_rate(self):
        return self.__pay_rate