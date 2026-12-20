# Name: Bhavika Sahu | Roll No: RU-25-10387 | Unit: 3 | Question: 3.1
# Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, name, opening_balance=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6 to 12 digits.")
        self._account_number = account_number  # protected attribute
        self.name = name
        self.__balance = float(opening_balance)  # private balance
        self.transaction_history = [f"Account opened with Rs. {self.__balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.transaction_history.append(f"Deposited Rs. {amount:.2f}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft prevented.")
        else:
            self.__balance -= amount
            self.transaction_history.append(f"Withdrew Rs. {amount:.2f}")
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Invalid transfer amount or insufficient balance.")
            return
        self.__balance -= amount
        other.__balance += amount
        self.transaction_history.append(f"Transferred Rs. {amount:.2f} to {other._account_number}")
        other.transaction_history.append(f"Received Rs. {amount:.2f} from {self._account_number}")
        print("Transfer successful.")

    def show(self):
        print(f"{self.name} | A/C: {self._account_number} | Balance: Rs. {self.__balance:.2f}")

    def show_history(self):
        for entry in self.transaction_history:
            print("-", entry)

    @classmethod
    def update_interest_rate(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate / 100
            print("Interest rate updated.")
        else:
            print("Rate cannot be negative.")

accounts = {}
while True:
    print("\n1.Create account 2.Deposit 3.Withdraw 4.Transfer 5.Show accounts 6.Transaction history 7.Update interest rate 0.Exit")
    choice = input("Choose: ")
    try:
        if choice == "1":
            number = input("Account number (6-12 digits): ")
            if number in accounts:
                print("Account already exists.")
                continue
            name = input("Account holder name: ")
            balance = float(input("Opening balance: "))
            if balance < 0:
                print("Opening balance cannot be negative.")
                continue
            accounts[number] = BankAccount(number, name, balance)
            print("Account created. Total accounts:", BankAccount.total_accounts)
        elif choice in ("2", "3"):
            number = input("Account number: ")
            if number not in accounts:
                print("Account not found.")
                continue
            amount = float(input("Amount: "))
            if choice == "2":
                accounts[number].deposit(amount)
            else:
                accounts[number].withdraw(amount)
        elif choice == "4":
            source = input("From account: ")
            target = input("To account: ")
            amount = float(input("Amount: "))
            if source not in accounts or target not in accounts:
                print("Both accounts must exist.")
            elif source == target:
                print("Choose two different accounts.")
            else:
                accounts[source].transfer(accounts[target], amount)
        elif choice == "5":
            for account in accounts.values():
                account.show()
        elif choice == "6":
            number = input("Account number: ")
            if number in accounts:
                accounts[number].show_history()
            else:
                print("Account not found.")
        elif choice == "7":
            BankAccount.update_interest_rate(float(input("New annual interest rate (%): ")))
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Input error:", error)
