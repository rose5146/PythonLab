class BankAccount:
    def __init__(self, name, acc_no, acc_type, balance=0):
        self.name = name
        self.acc_no = acc_no
        self.acc_type = acc_type
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount")
            return
        self.balance += amount
        print("Deposited", amount, "| New balance:", self.balance)

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print("Withdrew", amount, "| New balance:", self.balance)

    def display(self):
        print("Name           :", self.name)
        print("Account number :", self.acc_no)
        print("Account type   :", self.acc_type)
        print("Balance        :", self.balance)

print("Enter Details")
name=input("Enter Account Holders Name:")
acno=int(input("Enter Account Number:"))
type=input("Enter Account Type:")
bal=float(input("Enter Balance:"))

acc = BankAccount(name, acno, type, bal)
acc.display()

while True:
	print("1. Deposit")
	print("2. Withdraw")
	print("3. Display")
	print("4. Exit")
	choice=int(input("Enter your choice: "))

	if choice==1:
		amount=float(input("Enter Deposit Amount: "))
		acc.deposit(amount)
	elif choice==2:
		amount=float(input("Enter Withdraw Amount: "))
		acc.withdraw(amount)
	elif choice==3:
		acc.display()
	elif choice==4:
		break
	else:
		print("Invalid choice")

