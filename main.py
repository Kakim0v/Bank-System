from bank import Bank
from account import Account

MyBank = Bank("MyBank")

aidos = Account("Aidos", 50000000)
arai = Account("Arai", 1000000)

MyBank.add_account(aidos)
MyBank.add_account(arai)

aidos.withdraw(500)
arai.deposit(500)

print(MyBank)
print(aidos)
print(arai)