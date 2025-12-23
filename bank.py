from account import Account
class Bank:
    def __init__(self, name):
        self.name = name
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)
        print(f'Account {account.account_holder} added')

    def find_account(self, account_holder):
        for acc in self.accounts:
            if acc == account_holder:
                return acc

    def __str__(self):
        return f"Bank: {self.name}, Total Accounts: {len(self.accounts)}"