
class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth)


a1=float(input("Enter length of first rectangle:"))
b1=float(input("Enter breadth of first rectangle:"))
a2=float(input("Enter length of second rectangle:"))
b2=float(input("Enter breadth of second rectangle:"))


r1 = Rectangle(a1,b1)
r2 = Rectangle(a2,b2)

print("Rectangle 1:")
print("Area:", r1.area())
print("Perimeter:", r1.perimeter())

print("\nRectangle 2:")
print("Area:", r2.area())
print("Perimeter:", r2.perimeter())

if r1.area() > r2.area():
    print("First rectangle has greater area.")
elif r1.area() < r2.area():
    print("Second rectangle has greater area.")
else:
    print("Both rectangles have equal area.")
