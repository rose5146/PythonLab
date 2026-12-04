import graphics.rectangle
from graphics import circle as c
from graphics.graphics3d import cuboid as cube, sphere as s

print("1. Area of rectangle")
print("2. Perimeter of rectangle")
print("3. Area of circle")
print("4. Perimeter of circle")
print("5. Area of Cuboid")
print("6. perimeter of cuboid")
print("7. Area of sphere")
print("8. perimeter of sphere")

choice=int(input("Enter your choice: "))

if choice==1:
        l=float(input("Enter the length of the rectangle: "))
        b=float(input("Enter the breadth of the rectangle: "))
        print("Rectangle Area: ",graphics.rectangle.area(l,b))
elif choice==2:
        l=float(input("Enter the length of the rectangle: "))
        b=float(input("Enter the breadth of the rectangle: "))
        print("Rectangle Perimeter: ",graphics.rectangle.perimeter(l,b))
elif choice==3:
        r=float(input("Enter the radius of the circle:"))
        print("Circle Area:",c.area(r))
elif choice==4:
        r=float(input("Enter the radius of the circle:"))
        print("Circle Perimeter:",c.perimeter(r))
elif choice==5:
        l=float(input("Enter the length of the cuboid: "))
        b=float(input("Enter the breadth of the cuboid: "))
        h=float(input("Enter the height of the cuboid: "))
        print("Cuboid Area:",cube.area(l,b,h))
elif choice==6:
        l=float(input("Enter the length of the cuboid: "))
        b=float(input("Enter the breadth of the cuboid: "))
        h=float(input("Enter the height of the cuboid: "))
        print("Cuboid Perimeter:",cube.perimeter(l,b,h))
elif choice==7:
        r=float(input("Enter the radius of the sphere:"))
        print("Sphere Area:",s.area(r))
elif choice==8:
        r=float(input("Enter the radius of the sphere:"))
        print("Sphere Perimeter:",s.perimeter(r))
else:
        print("Invalid Choice")

