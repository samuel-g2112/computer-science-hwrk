class BankAccount:
    def __init__(self, forename, surname, starting_balance=0):
        self.__forename = forename
        self.__surname = surname
        self.__balance = starting_balance
        self.__transactionHistory = []

    def checkbalance(self):
        print("Account balance:", self.__balance)

    def withdraw(self, amount):
        if self.__balance >= amount:
            self.__balance = round(self.__balance - amount, 2)
        else:
            print("Insufficient funds in account")
        print("Account balance:", self.__balance)
        self.__transactionHistory.append(f"Withdraw:{amount}")

    def deposit(self, amount):
        self.__balance = round(self.__balance + amount, 2)
        print("Account balance:", self.__balance)

class SavingsAccount(BankAccount):
    def __init__(self, forename, surname, interestpercentage, starting_balance=0, compoundsperyear=1, ):
        super().__init__(self, forename, surname)
        self.__interestpercentage = interestpercentage
        self.__compoundsperyear = compoundsperyear
        self.__balance = starting_balance

    def save(self, waittime):
        self.__balance = self.__balance * (1+((self.__interestpercentage/100)/self.__compoundsperyear))**(self.__compoundsperyear*waittime)
        print(self.__balance)


account_a = BankAccount("Samuel", "González", 1000)
account_b = SavingsAccount("Valerio", "Dapit", 5, 1000, 12)

account_b.save(5)
