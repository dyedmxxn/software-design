from customErrors import *
from functools import wraps

def log_operation(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        print(f"[LOG]: running {func.__name__} with arguments {args}")
        return func(self, *args, **kwargs)
    return wrapper

def require_unlocked(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        if not self.is_unlocked:
            raise AuthError("Operation canceled: the wallet is locked!")
        return func(self, *args, **kwargs)
    return wrapper