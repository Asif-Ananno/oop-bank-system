from datetime import datetime

class Transaction:
    transaction_counter = 1
    def __init__(self,account,transaction_type,amount):
        self.transaction_id = Transaction.transaction_counter
        Transaction.transaction_counter += 1

        self.account = account
        self.transaction_type = transaction_type
        self.amount = amount
        self.timestamp = datetime.now()
    
    def display_transaction(self):
        print(f"Transaction ID: {self.transaction_id}")
        print(f"Type: {self.transaction_type}")
        print(f"Amount: {self.amount}")
        print(f"Account: {self.account.account_number}")
        print(f"Date: {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
        print("-" * 30)