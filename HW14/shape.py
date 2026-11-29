#class for shapes
class Shape:
    def __init__(self, sides):
        self.__sides = sides

    #mutator
    def set_sides(self, sides):
        self.__sides = sides

    #accesor area calculation
    def get_sides(self):
        return self.__sides

    #default area calculation
    def calculate_area(self):
        return 0
#subclass rectangle
class Rectangle(Shape):
    def __init__(self, length, breath, sides):
        Shape.__init__(self, sides)
        self.__length = length
        self.__breath = breath

    #calculate rectange area
    def calculate_area(self):
        return self.__length * self.__breath
#subclass for circle
class Circle(Shape):
    def __init__(self, radius, sides):
        Shape.__init__(self, sides)
        self.__radius = radius

    #calculate circle area
    def calculate_area(self):
        return 3.14 * self.__radius * self.__radius

#subclass for triangle
class Triangle(Shape):
    def __init__(self, base, height, sides):
        Shape.__init__(self, sides)
        self.__base = base
        self.__height = height

    #calculate the triangles area
    def calculate_area(self):
        return 0.5 * self.__base * self.__height