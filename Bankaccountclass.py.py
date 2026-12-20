class BankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance

    def deposit(self):
        
        amount=int(input("Enter amount to be deposited: "))
        self.balance+=amount
        print("Amount deposited successfully")

    def withdraw(self):
        amount=int(input("Enter amount for withdrawal: "))
        if amount<=self.balance:

            self.balance -= amount
            print("Amount withdrawn successfully")
            
        else:
            print("Insufficient balance")

    def display_balance(self):
        print("Account holder: ",self.name)
        print("Available balance: ",self.balance)

b=BankAccount('Hari',80000)
b.deposit()
b.withdraw()
b.display_balance()




        