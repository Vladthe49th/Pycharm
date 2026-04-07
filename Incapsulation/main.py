from account import BankAccount

acc1 = BankAccount("Vladick", 1000, "maythe4th")
acc2 = BankAccount("Donald Trump", 50, "buildawall")

print(acc1)

acc1 += 500
print(acc1.balance)

acc1.transfer(acc2, 300, "1234")

print(acc1)
print(acc2)

print(acc1 == acc2)
print(bool(acc1))