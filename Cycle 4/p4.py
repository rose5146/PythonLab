sq=lambda a:a*a
rect=lambda l,b:l*b
tri=lambda h,b:0.5*b*h

a=float(input("Enter side of square:"))
l=float(input("Enter length of rectangle:"))
b=float(input("Enter breadth of rectangle:"))
base=float(input("Enter base of triangle:"))
h=float(input("Enter height of triangle:"))

print("Area of square:",sq(a))
print("Area of rectangle:",rect(l,b))
print("Area of triangle:",tri(h,base))
