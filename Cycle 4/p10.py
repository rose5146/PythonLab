import math
def permutation(n,r):
	res=math.factorial(n)/math.factorial(n-r)
	print("Permutation: ",res)

def combination(n,r):
	res=math.factorial(n)/(math.factorial(r)*math.factorial(n-r))
	print("Combination: ",res)

n=int(input("Enter the number of objects:"))
r=int(input("Enter the time taken:"))
permutation(n,r)
combination(n,r)
