# Encapsulation: internal balance state is protected behind methods and a property
class BankAccount:
    def __init__(self, owner, initial_balance=0):
        self.owner = owner
        self.__balance = max(0, initial_balance)

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print(f"[{self.owner}] Deposit amount must be greater than 0.")
            return False

        self.__balance += amount
        print(f"[{self.owner}] Deposited Rs. {amount}. New balance: Rs. {self.__balance}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print(f"[{self.owner}] Withdrawal amount must be greater than 0.")
            return False

        if amount > self.__balance:
            print(f"[{self.owner}] Insufficient balance. Available: Rs. {self.__balance}")
            return False

        self.__balance -= amount
        print(f"[{self.owner}] Withdrew Rs. {amount}. Remaining balance: Rs. {self.__balance}")
        return True

    def show_summary(self):
        print("\n=== Account Summary ===")
        print(f"Account Holder : {self.owner}")
        print(f"Current Balance: Rs. {self.__balance}")


account = BankAccount("Ali", 1000)
account.deposit(500)
account.withdraw(300)
account.withdraw(2000)  # Insufficient funds check
account.deposit(-50)    # Invalid amount check
account.show_summary()