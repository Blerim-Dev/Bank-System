from abc import ABC, abstractmethod
class TransactionLogger(ABC):
    @abstractmethod
    def log_transaction(self, message):
        pass

class ConsoleLogger(TransactionLogger):
    def log_transaction(self, message):
        print(f"Veprimi: {message}")

class Account(ABC):
    def __init__(self, account_number, account_holder, balance=0):
        self._account_number = account_number
        self._account_holder = account_holder
        self._balance = balance
        self.logger = ConsoleLogger()

    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self._balance

    @staticmethod
    def validate_amount(amount):
        if amount <= 0:
            raise ValueError("Shuma duhet të jetë pozitive.")

    def deposit(self, amount):
        self.validate_amount(amount)
        self._balance += amount
        self.logger.log_transaction(
            f"{amount:g}$ u depozituan në llogarinë {self.account_number}. Bilanci: {self.balance:g}$")

    @abstractmethod
    def withdraw(self, amount):
        pass

    def display(self):
        print(f"Llogaria: {self.account_number}")
        print(f"Emri: {self._account_holder}")
        print(f"Bilanci: {self.balance:g}$")

class SavingsAccount(Account):
    def __init__(self, account_number, account_holder, balance=0, interest_rate=0.02):
        super().__init__(account_number, account_holder, balance)
        self.interest_rate = interest_rate

    def withdraw(self, amount):
        self.validate_amount(amount)
        if amount > self.balance:
            print("Nuk lejohet tërheqje mbi bilancin në llogarinë e kursimeve.")
            return

        self._balance -= amount
        self.logger.log_transaction(
            f"{amount:g}$ u tërhoqën nga llogaria {self.account_number}. Bilanci: {self.balance:g}$")


class CheckingAccount(Account):
    def __init__(self, account_number, account_holder, balance=0, overdraft_limit=500):
        super().__init__(account_number, account_holder, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        self.validate_amount(amount)
        if amount > self.balance + self.overdraft_limit:
            print("Kalohet limiti i overdraft-it.")
            return

        self._balance -= amount
        self.logger.log_transaction(
            f"{amount:g}$ u tërhoqën nga llogaria {self.account_number}. Bilanci: {self.balance:g}$")


class Bank:
    def __init__(self):
        self.accounts = []

    def add_account(self, account):
        if self.find_account(account.account_number):
            print("Ekziston një llogari me këtë numër.")
            return
        self.accounts.append(account)
        print("Llogaria u shtua me sukses.")

    def find_account(self, account_number):
        for acc in self.accounts:
            if acc.account_number == account_number:
                return acc
        return None

    def transfer(self, from_acc, to_acc, amount):
        from_acc.withdraw(amount)
        to_acc.deposit(amount)
        print("Transferimi u krye me sukses.")


def shto_llogari(banka):
    lloji = input("1. Kursimi | 2. Rrjedhëse: ").strip()
    numri = input("Numri i llogarisë: ").strip()
    emri = input("Emri i klientit: ").strip()
    bilanci = float(input("Bilanci fillestar: "))

    if lloji == "1":
        interesi = float(input("Norma e interesit: "))
        llogaria = SavingsAccount(numri, emri, bilanci, interesi)
    elif lloji == "2":
        overdraft = float(input("Limiti overdraft: "))
        llogaria = CheckingAccount(numri, emri, bilanci, overdraft)
    else:
        print("Opsion i pavlefshëm.")
        return

    banka.add_account(llogaria)


def terhiq_para(banka):
    numri = input("Numri i llogarisë: ")
    llogaria = banka.find_account(numri)
    if not llogaria:
        print("Llogaria nuk u gjet.")
        return
    try:
        shuma = float(input("Shuma: "))
        llogaria.withdraw(shuma)
    except ValueError:
        print("Gabim! Fut një vlerë pozitive")


def depozito_para(banka):
    numri = input("Numri i llogarisë: ")
    llogaria = banka.find_account(numri)
    if not llogaria:
        print("Llogaria nuk u gjet.")
        return
    try:
        shuma = float(input("Shuma: "))
        llogaria.deposit(shuma)
    except ValueError:
        print("Gabim! Fut një vlerë pozitive")


def shfaq_llogaritë(banka):
    if not banka.accounts:
        print("Nuk ka llogari.")
        return
    for acc in banka.accounts:
        print("-" * 20)
        acc.display()


def transfero_para(banka):
    nga = banka.find_account(input("Nga llogaria: "))
    ne = banka.find_account(input("Në llogarinë: "))
    if not nga or not ne:
        print("Një nga llogaritë nuk u gjet.")
        return
    try:
        shuma = float(input("Shuma: "))
        banka.transfer(nga, ne, shuma)
    except ValueError:
        print("Gabim! Fut një vlerë pozitive")


def menu(banka):
    while True:
        print("""
--- MENUJA E BANKËS ---
1. Shto llogari
2. Tërhiq para
3. Depozito para
4. Shfaq llogaritë
5. Transfero para
6. Dil""")
        zgjedhja = input("Zgjidh një opsion(nga 1-6): ")

        if zgjedhja == "1":
            shto_llogari(banka)
        elif zgjedhja == "2":
            terhiq_para(banka)
        elif zgjedhja == "3":
            depozito_para(banka)
        elif zgjedhja == "4":
            shfaq_llogaritë(banka)
        elif zgjedhja == "5":
            transfero_para(banka)
        elif zgjedhja == "6":
            print("Po del nga programi. Mirupafshim!")
            break
        else:
            print("Opsion i pavlefshëm.")


if __name__ == "__main__":
    banka = Bank()
    menu(banka)
