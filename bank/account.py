from bank.transaction import Transaction

class Account:
    account_counter = 1000

    def __init__(self,customer):
        self.account_number = Account.account_counter
        Account.account_counter += 1
        self.customer = customer
        self.balance = 0.0
    
    def deposite(self,amount):
        if amount < 0:
            print("Deposite must be postive(Greater than Zero)")
            return
        else:
            self.balance = self.balance + amount
            print(f"Deposited: {amount}. New Balance: {self.balance}")
            t = Transaction(self,"deposite",amount)
            t.display_transaction()

    def withdraw(self,amount):
        if amount<0:
            print("Withdraw amount must be positive(Greater than Zero)")
            return
        if amount > self.balance:
            print("Insufficient Balance")
            return
        else:
            self.balance = self.balance - amount
            print(f"Withdrew: {amount}. New Balance: {self.balance}")
            t = Transaction(self, "Withdraw", amount)
            t.display_transaction()
    
    def display_balance(self):
        print(f"Account {self.account_number} balance: {self.balance}")

class SavingsAccount(Account):
    def __init__(self,customer, interest_rate=0.03):
        super().__init__(customer)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        interest = self.balance * self.interest_rate
        print(f"Interest for account {self.account_number} = {interest}")
        return interest

class CurrentAccount(Account):
    def __init__(self,customer,overdraft_limit=1000):
        super().__init__(customer)
        self.overdraft_limit = overdraft_limit
    
    def withdraw(self, amount):
        if amount > self.balance + self.overdraft_limit:
            print("Exceeded overdraft limit")
            return
        else:
            self.balance = self.balance - amount
            print(f"Withdrew {amount}. New balance = {self.balance}")

            t = Transaction(self, "Withdraw(current Acount)", amount)
            t.display_transaction()
        

