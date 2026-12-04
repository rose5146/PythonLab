def p1(n):
	if n<=1:
		return n
	else:
		return p1(n-1)+p1(n-2)

n=int(input("Enter a number: "));
print("Fibonacci Series: ")
for i in range(n):
	print(p1(i),end="")


