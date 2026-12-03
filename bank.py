class BankAccount:
    def __init__(self, account_number, name, account_type, balance=0.0):
        self.account_number = account_number
        self.name = name
        self.account_type = account_type
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully. New balance: ₹{self.balance}")
        else:
            print("Invalid deposit amount. Please enter a positive value.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount. Please enter a positive value.")
        elif amount > self.balance:
            print(f"Insufficient balance! Available balance: ₹{self.balance}")
        else:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully. Remaining balance: ₹{self.balance}")

    def display_details(self):
        print("\n--- Account Details ---")
        print(f"Account Number : {self.account_number}")
        print(f"Account Holder : {self.name}")
        print(f"Account Type   : {self.account_type}")
        print(f"Balance        : ₹{self.balance}")
        print("-----------------------")


print("=== Create Your Bank Account ===")
acc_num = input("Enter Account Number: ")
acc_name = input("Enter Account Holder Name: ")
acc_type = input("Enter Account Type (Savings/Current): ")
initial_bal = float(input("Enter Initial Balance: "))

account = BankAccount(acc_num, acc_name, acc_type, initial_bal)

while True:
    print("\n=== Banking Menu ===")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Account Details")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        amount = float(input("Enter amount to deposit: "))
        account.deposit(amount)
    elif choice == '2':
        amount = float(input("Enter amount to withdraw: "))
        account.withdraw(amount)
    elif choice == '3':
        account.display_details()
    elif choice == '4':
        print("Thank you for banking with us!")
        break
    else:
        print("Invalid choice!!")
