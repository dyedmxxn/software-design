from customErrors import *
from eWallet import EWallet

if __name__ == "__main__":
    print("Created an e-wallet for John")
    wallet1 = EWallet("John")
    wallet1.show()
    print("\n=======================================\n")

    print("Attempt to deposit 1000$:")
    try:
        wallet1.deposit(1000)
        print(f"Deposit succeeded! Balance: {wallet1.get_balance()}$")
    except TransactionError as e:
        print(f"{e}")
    print("\n=======================================\n")

    print("Attempt to deposit -100$:")
    try:
        wallet1.deposit(-100)
        print(f"Deposit succeeded! Balance: {wallet1.get_balance()}$")
    except TransactionError as e:
        print(f"{e}")
    print("\n=======================================\n")

    print("Attempt to withdraw 100$ from locked wallet:")
    try:
        withdraw1 = wallet1.withdraw(100)
        print(f"Withdraw succeeded! Balance: {wallet1.get_balance()}$")
    except AuthError as e:
        print(f"{e}")
    print("\n=======================================\n")

    wallet1.unlock()

    print("Attempt to withdraw 1100$:")
    try:
        withdraw1 = wallet1.withdraw(1100)
        print(f"Withdraw succeeded! Balance: {wallet1.get_balance()}$")
    except TransactionError as e:
        print(f"{e}")
    print("\n=======================================\n")

    print("Attempt to withdraw -100$:")
    try:
        withdraw1 = wallet1.withdraw(-100)
        print(f"Withdraw succeeded! Balance: {wallet1.get_balance()}$")
    except TransactionError as e:
        print(f"{e}")
    print("\n=======================================\n")


    print("Attempt to withdraw 100$:")
    try:
        withdraw1 = wallet1.withdraw(100)
        print(f"Withdraw succeeded! Balance: {wallet1.get_balance()}$")
    except TransactionError as e:
        print(f"{e}")
    print("\n=======================================\n")

    wallet1.show()