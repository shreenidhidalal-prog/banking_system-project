from abc import ABC, abstractmethod
from datetime import datetime


# =====================================
# 1. ABSTRACTION
# =====================================

class Bank(ABC):

    @abstractmethod
    def calculate_interest(self):
        pass


# =====================================
# 2. BANK ACCOUNT CLASS
# =====================================

class BankAccount(Bank):

    def __init__(self, account_number, name, balance=0):

        self.account_number = account_number
        self.name = name
        self.__balance = balance

        self.transactions = []

        self.add_transaction("Account Created", balance)

    # Get balance
    def get_balance(self):
        return self.__balance

    # Add transaction
    def add_transaction(self, transaction_type, amount):

        date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        self.transactions.append({
            "Date": date,
            "Type": transaction_type,
            "Amount": amount,
            "Balance": self.__balance
        })

    # Deposit money
    def deposit(self, amount):

        if amount <= 0:
            print("Please enter a valid amount!")

        else:
            self.__balance += amount

            self.add_transaction("Deposit", amount)

            print("Money deposited successfully!")

    # Withdraw money
    def withdraw(self, amount):

        if amount <= 0:
            print("Please enter a valid amount!")

        elif amount > self.__balance:
            print("Insufficient balance!")

        else:
            self.__balance -= amount

            self.add_transaction("Withdrawal", amount)

            print("Money withdrawn successfully!")

    # Display account details
    def display_details(self):

        print("\n------ ACCOUNT DETAILS ------")

        print("Account Number:", self.account_number)
        print("Account Holder:", self.name)
        print("Available Balance:", self.__balance)

    # Transaction history
    def show_transactions(self):

        print("\n------ TRANSACTION HISTORY ------")

        if not self.transactions:
            print("No transactions found.")

        else:

            for transaction in self.transactions:

                print("\nDate:", transaction["Date"])
                print("Type:", transaction["Type"])
                print("Amount:", transaction["Amount"])
                print("Balance:", transaction["Balance"])

    # Polymorphism
    def calculate_interest(self):

        return self.__balance * 0.04


# =====================================
# 3. INHERITANCE
# =====================================

class SavingsAccount(BankAccount):

    def calculate_interest(self):

        return self.get_balance() * 0.06


# =====================================
# 4. BANKING SYSTEM CLASS
# =====================================

class BankingSystem:

    def __init__(self):

        self.accounts = {}

    # Create account
    def create_account(self):

        print("\n------ CREATE ACCOUNT ------")

        account_number = input("Enter account number: ").strip()

        if not account_number:
            print("Account number cannot be empty!")
            return

        if account_number in self.accounts:
            print("Account already exists!")
            return

        name = input("Enter account holder name: ").strip()

        if not name:
            print("Name cannot be empty!")
            return

        try:

            balance = float(input("Enter initial deposit: "))

            if balance < 0:
                print("Initial balance cannot be negative!")
                return

            account = SavingsAccount(
                account_number,
                name,
                balance
            )

            self.accounts[account_number] = account

            print("Account created successfully!")

        except ValueError:

            print("Please enter a valid amount!")

    # Find account
    def find_account(self):

        account_number = input("Enter account number: ").strip()

        account = self.accounts.get(account_number)

        if account is None:
            print("Account not found!")

        return account

    # Deposit money
    def deposit_money(self):

        account = self.find_account()

        if account:

            try:

                amount = float(input("Enter deposit amount: "))

                account.deposit(amount)

            except ValueError:

                print("Please enter a valid amount!")

    # Withdraw money
    def withdraw_money(self):

        account = self.find_account()

        if account:

            try:

                amount = float(input("Enter withdrawal amount: "))

                account.withdraw(amount)

            except ValueError:

                print("Please enter a valid amount!")

    # Check balance
    def check_balance(self):

        account = self.find_account()

        if account:

            print("Available Balance:", account.get_balance())

    # Account details
    def account_details(self):

        account = self.find_account()

        if account:

            account.display_details()

    # Transaction history
    def transaction_history(self):

        account = self.find_account()

        if account:

            account.show_transactions()

    # Calculate interest
    def interest_details(self):

        account = self.find_account()

        if account:

            interest = account.calculate_interest()

            print("Interest Amount:", interest)

    # Main menu
    def menu(self):

        while True:

            print("\n================================")
            print("       PYTHON BANKING SYSTEM")
            print("================================")

            print("1. Create Account")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Check Balance")
            print("5. Account Details")
            print("6. Transaction History")
            print("7. Calculate Interest")
            print("8. Exit")

            print("================================")

            choice = input("Enter your choice (1-8): ")

            if choice == "1":

                self.create_account()

            elif choice == "2":

                self.deposit_money()

            elif choice == "3":

                self.withdraw_money()

            elif choice == "4":

                self.check_balance()

            elif choice == "5":

                self.account_details()

            elif choice == "6":

                self.transaction_history()

            elif choice == "7":

                self.interest_details()

            elif choice == "8":

                print("\nThank you for using our Banking System!")
                print("Goodbye!")

                break

            else:

                print("Invalid choice! Please try again.")


# =====================================
# 5. MAIN PROGRAM
# =====================================

if __name__ == "__main__":

    bank = BankingSystem()

    print("\nWelcome to Python Banking System!")

    bank.menu()