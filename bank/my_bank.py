from bank.account import Account, SavingsAccount, CurrentAccount

class Bank:
    def __init__(self,name):
        self.name = name
        self.customers = {}
        self.accounts = {}
    
    def add_customer(self,customer):
        self.customers[customer.customer_id] = customer
        print(f"Customer {customer.name} added with ID {customer.customer_id}")
    
    def open_account(self, customer, account_type="Savings", **kwargs):
        if account_type.lower() == "savings":
            account = SavingsAccount(customer, **kwargs)
        elif account_type.lower() == "current":
            account = CurrentAccount(customer, **kwargs)
        else:
            print("invalid account type")
            return None
        
        self.accounts[account.account_number] = account
        print(f"{account_type} Account {account.account_number} openned for {customer.name}")
        return account
    
    def deposite(self,account_number,amount):
        if account_number in self.accounts:
            self.accounts[account_number].deposite(amount)
        else:
            print("Account not found")
    
    def withdraw(self,account_number,amount):
        if account_number in self.accounts:
            self.accounts[account_number].withdraw(amount)
        else:
            print("Account not found")
    
    def transfer(self,from_acc,to_acc,amount):
        if from_acc in self.accounts and to_acc in self.accounts:
            print(f"Transfering {amount} from {from_acc} to {to_acc}")
            self.accounts[from_acc].withdraw(amount)
            self.accounts[to_acc].deposite(amount)
        else:
            print("One or both accounts not found")

        