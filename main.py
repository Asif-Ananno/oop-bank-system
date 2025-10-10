from bank.my_bank import Bank
from bank.customer import Customer

# Create bank
b = Bank("My Bank")

# Add customers
c1 = Customer("Asif", "Dhaka", "012345")
b.add_customer(c1)

# Open accounts
acc1 = b.open_account(c1, "Savings")

# Deposit and withdraw via bank
b.deposite(acc1.account_number, 5000)
b.withdraw(acc1.account_number, 1000)


c2 = Customer("Ananno","Dhaka", "0123466")
b.add_customer(c2)

acc2 = b.open_account(c2,"Current")

b.deposite(acc2.account_number,8000)

b.transfer(acc2.account_number,acc1.account_number,4000)
