###########################################################
# Encapsulation
###########################################################

class BankAccount:

    def __init__(self, owner, bank_name, balance):
        self.owner = owner
        self.__bank_name = bank_name
        self._balance = balance

    # def deposit(self, amount):
    #     if amount > 0:
    #         self._balance += amount

    def _check_amount(self, amount):
        if amount > 0:
            return True
        else:
            return False

    def _increase_balance(self, amount):
        if self._check_amount(amount):
            self._balance += amount

    def deposit(self, amount):
        self._increase_balance(amount)

    def withdraw(self, amount):
        if amount > 0:
            self._balance -= amount

    def show_info(self):
        print('##### Bank Account Info #####')
        print(f'Owner: {self.owner}')
        print(f'Bank Name: {self.__bank_name}')
        print(f'Balance: {self._balance}')
        print('#############################')


# bank_account = BankAccount('John', 'BOG', 1000)
# print(bank_account.owner)
# print(bank_account.bank_name)
# print(bank_account.balance)
# bank_account.deposit(20)
# bank_account.show_info()
# print(bank_account.owner)
# print(bank_account._BankAccount__bank_name)




###########################################################
# getter/setter/deleter
###########################################################


class BankAccount:

    def __init__(self, owner, bank_name, balance):
        self.owner = owner
        self._bank_name = bank_name
        self._balance = balance

    @property
    def bank_name(self):
        return self._bank_name

    @bank_name.setter
    def bank_name(self, value):
        self._bank_name = value

    @bank_name.deleter
    def bank_name(self):
        del self._bank_name


    def _check_amount(self, amount):
        if amount > 0:
            return True
        else:
            return False

    def _increase_balance(self, amount):
        if self._check_amount(amount):
            self._balance += amount

    def deposit(self, amount):
        self._increase_balance(amount)

    def withdraw(self, amount):
        if amount > 0:
            self._balance -= amount

    def show_info(self):
        print('##### Bank Account Info #####')
        print(f'Owner: {self.owner}')
        print(f'Bank Name: {self._bank_name}')
        print(f'Balance: {self._balance}')
        print('#############################')

# bank_account = BankAccount('John', 'BOG', 1000)
# print(bank_account.bank_name)
# bank_account.bank_name = 'TBC'
# print(bank_account.bank_name)
# del bank_account.bank_name
# print(bank_account.bank_name)