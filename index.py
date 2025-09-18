
import math

class Triangle:
    def __init__(self, base, height):
        self.__base = base
        self.__height = height
    def area(self):
        return 0.5 * self.__base * self.__height

class Rectangle:
    def __init__(self, length, width):
        self.__length = length
        self.__width = width
    def area(self):
        return self.__length * self.__width

class RegularPolygon:
    def __init__(self, sides, side_length):
        self.__sides = sides
        self.__side_length = side_length
    def area(self):
        n = self.__sides
        s = self.__side_length
        return (n * s ** 2) / (4 * math.tan(math.pi / n))


def main():
    print("Polygon Area Calculator")
    print("1. Triangle")
    print("2. Rectangle")
    print("3. Regular Polygon")
    choice = input("Enter your choice (1/2/3): ")
    if choice == '1':
        base = float(input("Enter base: "))
        height = float(input("Enter height: "))
        poly = Triangle(base, height)
    elif choice == '2':
        length = float(input("Enter length: "))
        width = float(input("Enter width: "))
        poly = Rectangle(length, width)
    elif choice == '3':
        sides = int(input("Enter number of sides: "))
        side_length = float(input("Enter side length: "))
        poly = RegularPolygon(sides, side_length)
    else:
        print("Invalid choice")
        return
    # Polymorphism: poly can be any shape, but we call area() the same way
    print("Area:", poly.area())

if __name__ == "__main__":
    main()
