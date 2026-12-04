def add(*args):
        """this function gives the result of variable length add functions"""
        total=0
        for i in args:
                total=total+i
        return total
print(add.__doc__)
a=int(input("enter the no:"))
b=int(input("enter the no:"))
print("addition of a,b:",add(a,b))
c=int(input("enter the no:"))
print("addition of a,b,c:",add(a,b,c))
