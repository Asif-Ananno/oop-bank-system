from bank.customer import Customer
from bank.account import Account, SavingsAccount, CurrentAccount

c1 = Customer("Asif Rahman", "Dhaka", "01765858455")
s_acc1 = SavingsAccount(c1)
c_acc1 = CurrentAccount(c1)

#deposite
s_acc1.deposite(1000)
c_acc1.deposite(500)

#withdraw
s_acc1.withdraw(200)
print("======================================")
c_acc1.withdraw(700)
print("======================================")

s_acc1.calculate_interest()
print("======================================")

# Display balances
s_acc1.display_balance()
print("======================================")
c_acc1.display_balance()
print("======================================")
print("======================================")

c2 = Customer("Ananno", "Dhaka", "01856550561")
c2.display_info()
print("======================================")

acc2 = Account(c2)
acc2.deposite(1000)
print("======================================")
acc2.display_balance()
print("======================================")
acc2.withdraw(200)
acc2.display_balance()