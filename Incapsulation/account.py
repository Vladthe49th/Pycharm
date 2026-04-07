

class BankAccount:
    def __init__(self, owner: str, balance: float, password: str, is_active: bool = True):
        self.owner = owner
        self.__balance = 0
        self.__password = password
        self._is_active = is_active

        self.deposit(balance)  # validation

    # Incapsulation properties

    @property
    def balance(self):
        return self.__balance

    def check_password(self, password: str) -> bool:
        return self.__password == password


    # Methods

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Deposit must be more than 0!")
        self.__balance += amount

    def withdraw(self, amount: float, password: str):
        if not self.check_password(password):
            raise PermissionError("Wrong password!")

        if amount <= 0:
            raise ValueError("You must withdraw more than 0!")

        if amount > self.__balance:
            raise ValueError("Not enough money!")

        self.__balance -= amount

    def transfer(self, other_account, amount: float, password: str):
        if not isinstance(other_account, BankAccount):
            raise TypeError("You must transfer it to BankAccount!")

        self.withdraw(amount, password)
        other_account.deposit(amount)

    def get_info(self):
        return f"Owner: {self.owner}, Balance: {self.__balance}"

 # Magical methods

    def __str__(self):
        return f"Balance {self.owner}: {self.__balance} uah"

    def __repr__(self):
        return f"BankAccount(owner='{self.owner}', balance={self.__balance})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return False
        return self.owner == other.owner and self.__balance == other.__balance

    def __bool__(self):
        return self._is_active and self.__balance > 0

    def __add__(self, amount):
        if amount <= 0:
            raise ValueError("You can`t add less than 0!")
        self.deposit(amount)
        return self

    def __sub__(self, amount):
        if amount <= 0:
            raise ValueError("You can`t withdraw less than 0!")
        if amount > self.__balance:
            raise ValueError("Not enough money!")
        self.__balance -= amount
        return self