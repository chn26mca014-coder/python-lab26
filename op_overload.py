
class Rectangle:
    def __init__(self, length, width):
        self.__length = length
        self.__width = width

    def area(self):
        return self.__length * self.__width

    def __lt__(self, other):
        return self.area() < other.area()


a1=float(input("Enter length of first rectangle:"))
b1=float(input("Enter breadth of first rectangle:"))
a2=float(input("Enter length of second rectangle:"))
b2=float(input("Enter breadth of second rectangle:"))


r1 = Rectangle(a1,b1)
r2 = Rectangle(a2,b2)

if r1 < r2:
    print("\nRectangle 1 has smaller area")
else:
    print("\nRectangle 2 has smaller or equal area")
