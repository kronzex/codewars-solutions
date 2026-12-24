# URL: https://www.codewars.com/kata/5a03af9606d5b65ff7000009/train/python

class User:

    def __init__(self, name: str, balance: int, checking_account: bool):
        # the account holder's name
        self.name = name
        # the initial balance
        self.balance = balance
        # whether this user can issue checks to others
        self.checking_account = checking_account

    def withdraw(self, amount):
        """Withdraw `amount` from this account, if balance is sufficient"""
        if self.balance < amount:
            raise ValueError
        self.balance -= amount
        return f'{self.name} has {self.balance}.'

    def add_cash(self, amount):
        """Deposit `amount` into this account"""
        self.balance += amount
        return f'{self.name} has {self.balance}.'


    def check(self, issuer, amount):
        """Receive a check from `issuer` over `amount`, if possible

        `issuer` is the User issuing the check, i.e. the account the `amount` will be taken from
        `self` is the User receiving the check, i.e. the account the `amount` will be added to
        """
        if issuer.balance < amount or issuer.checking_account is False:
            raise ValueError
        issuer.balance -= amount
        self.balance += amount

        return f'{self.name} has {self.balance} and {issuer.name} has {issuer.balance}.'
