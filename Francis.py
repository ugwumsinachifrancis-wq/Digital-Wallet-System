# Base Class
class Account:
    def __init__(self, name, balance=0):
        self._name = name          # protected
        self.__balance = balance   # private

    def get_balance(self):
        return self.__balance

    def get_name(self):
        return self._name

    def set_name(self, name):
        self._name = name

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount!")
        else:
            self.__balance += amount
            print("Deposit successful. Balance:", self.__balance)


# Subclass: DigitalWallet
class DigitalWallet(Account):
    def __init__(self, name, balance=0, transaction_limit=1000):
        super().__init__(name, balance)
        self.__transaction_limit = transaction_limit

    def set_transaction_limit(self, limit):
        self.__transaction_limit = limit

    def get_transaction_limit(self):
        return self.__transaction_limit

    def send_money(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount > self.__transaction_limit:
            print("Exceeds transaction limit!")
        elif amount > self.get_balance():
            print("Insufficient balance!")
        else:
            # access private balance using method
            new_balance = self.get_balance() - amount
            self._Account__balance = new_balance
            print("Money sent. Balance:", new_balance)


# Subclass: SavingsAccount (simple extension)
class SavingsAccount(Account):
    pass


# ===== RUNNING THE CODE =====
wallet = DigitalWallet("Fechi", 500, 300)

wallet.deposit(200)      # valid
wallet.deposit(-50)      # invalid

wallet.send_money(100)   # valid
wallet.send_money(400)   # exceeds limit

print("Final Balance:", wallet.get_balance())
