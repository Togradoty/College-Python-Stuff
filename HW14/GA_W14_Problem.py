# -*- coding: utf-8 -*-
"""
Created on Sat Apr 13 21:17:37 2024

@author: og2360lu
"""

import shape

def main():
    
    # make object of class rectangle
    # length is 5, breath is 6 and sides is 4
    rect =  shape.Rectangle(5, 6, 4)
    
    # make object of class circle
    # radius is 5 and sides is 0
    circ = shape.Circle(5, 0)
    
    # make object of class triangle
    # base is 5, height is 6 and sides is 3
    tri = shape.Triangle(5, 6, 3)
    
    # Print sides and area of rectange
    print("Number of sides in rectange:",rect.get_sides())
    print("Rectange area:",rect.calculate_area())
    
    #Print the sides and area of circle
    print("Number of sides in circle:",circ.get_sides())
    print("Circle area:",circ.calculate_area())
    
    # Print the sides and area of triangle
    print("Number of sides in triangle:",tri.get_sides())
    print("Triangle area:",tri.calculate_area())
    
main()