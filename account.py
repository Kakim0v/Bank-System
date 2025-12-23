class Account:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f'Operation completed successfully')
        else:
            print(f'Deposit amount must be positive.')

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f'Operation completed successfully')
        elif amount > self.balance:
            print(f'Insufficient funds in the account')
        else:
            print(f'Withdraw amount must be positive')
    
    def get_balance(self):
        return self.balance
    
    def __str__(self):
        return f"Account holder: {self.account_holder}, Balance: {self.balance}"
    

# user1 = Account('Aidos', 500)
# user1.deposit(5500)
# print(user1.get_balance())

# user1.withdraw(2000)
# print(user1)