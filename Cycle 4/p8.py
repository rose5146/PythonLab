def comp(s1,s2,n):
	if(s1[:n]==s2[:n]):
		return True
	else:
		return False

a=input("Enter string 1: ")
b=input("Enter string 2: ")
n=int(input("Enter the limit: "))

if(comp(a,b,n)):
	print("True")
else:
	print("False")
