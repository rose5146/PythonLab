def add(a,b):
	return a+b

def sub(a,b):
	return a-b

def mul(a,b):
	return a*b

def div(a,b):
	return a/b

print("1.Addition")
print("2.Substraction")
print("3.Multiplication")
print("4.Division")

ch=int(input("Enter your choice:"))
a=float(input("Enter first number:"))
b=float(input("Enter second number:"))

if ch==1:
	print("Sum:",add(a,b))
elif ch==2:
	print("Difference:",sub(a.b))
elif ch==3:
	print("Product:",mul(a,b))
elif ch==4:
	if b!=0:
		print("Division: ",div(a,b))
	else:
		print("Cannot divide by zero")
else:
	print("Invalid Choice")


