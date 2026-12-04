def is_prime(n):
	if n<2:
		return False
	else:
		for i in range(2,int(n/2)):
			if n%i==0:
				return False
		return True

n=int(input("Enter number:"))
c=0
num=2
while c<n:
	if is_prime(num):
		c+=1
	num+=1
print(n,"th prime no:",num-1)
