class AuthError(Exception):
    pass

class TransactionError(Exception):
    pass

class InsufficientFundsError(TransactionError):
    pass

class InvalidAmountError(TransactionError):
    pass
