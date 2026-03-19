from customErrors import *
from typing import *
from decorators import *

class EWallet:
    def __init__(self, owner: str):
        self.owner = owner
        self._balance = 0
        self.is_unlocked = False

    def unlock(self):
        self.is_unlocked = True

    def lock(self):
        self.is_unlocked = False

    @log_operation
    def deposit(self, amount: int) -> None:
        if amount <= 0:
            raise InvalidAmountError("Deposit canceled: invalid amount specified!")
        else:
            self._balance += amount

    @log_operation
    @require_unlocked
    def withdraw(self, amount: int) -> int:
        if amount > self._balance:
            raise InsufficientFundsError("Withdraw canceled: insufficient funds")
        if amount <= 0:
            raise InvalidAmountError("Withdraw canceled: invalid amount specified!")
        self._balance -= amount
        return amount

    def get_balance(self) -> int:
        return self._balance

    def show(self):
        if self.is_unlocked:
            locked = "unlocked"
        else:
            locked = "locked"

        print(f"{self.owner}'s wallet is {locked} and has {self._balance}$")