def circle():
    radius = float(input("enter the radius:"))
    area = 3.14*radius*radius
    print(f"the area of circle is {area}")

def rectangle():
  length = float(input("enter the length:"))
  width = float(input("enter the width:"))
  area = length*width
  print("the area of the rectangle is:",area)

def square():
  side = float(input("enter the side:"))
  area=side*side;
  print("the area of the square is:",area)

def triangle():
  base = float(input("enter the base:"))
  height = float(input("enter the height:"))
  area = 1/2*base*height
  print("the area of the triangle is:",area)

def cylinder():
  radius = float(input("enter the radius:"))
  height = float(input("enter the height:"))
  area = 2*3.14*radius*height
  print("the area of the cylinder is:",area)

circle()
rectangle()
square()
triangle()
cylinder()