import random
from datetime import datetime

class Bank:
    def __init__(self, dob):
        self.unique_id = ''.join([str(random.randint(0, 9)) for _ in range(8)])
        self.dob = dob
        self.creation_date = datetime.now()
        self.balance = 0.0
        self.status = "Basic"

    def calc_user_age(self):
        birth_year = int(self.dob.split("-")[0])
        current_year = datetime.now().year
        return current_year - birth_year

    def get_creation_date(self):
        return self.creation_date.strftime("%Y-%m-%d")

    def get_member_status(self):
        age = self.calc_user_age()

        if age < 24:
            return "Under 24"

        if self.balance > 100000:
            self.status = "Platinum"
        elif self.balance >= 30000:
            self.status = "Green"
        elif self.balance >= 1000:
            self.status = "Yellow"
        else:
            self.status = "Red"

        return self.status

    def deposit(self, amount):
        if amount <= 0:
            return False
        self.balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        return True

# Store accounts
accounts = {}

def create_account():
    dob = input("Enter DOB (YYYY-MM-DD): ")
    acc = Bank(dob)
    accounts[acc.unique_id] = acc
    print(f"Account created! ID: {acc.unique_id}")

def update_account(acc_id):
    if acc_id in accounts:
        new_dob = input("Enter new DOB (YYYY-MM-DD): ")
        accounts[acc_id].dob = new_dob
        print("Account updated.")
    else:
        print("Account not found.")

def deposit(acc_id, amount):
    if acc_id in accounts and accounts[acc_id].deposit(amount):
        print("Deposit successful.")
    else:
        print("Deposit failed.")

def withdraw(acc_id, amount):
    if acc_id in accounts and accounts[acc_id].withdraw(amount):
        print("Withdrawal successful.")
    else:
        print("Withdrawal failed.")

def check_status(acc_id):
    if acc_id in accounts:
        status = accounts[acc_id].get_member_status()
        print(f"Status: {status}, Balance: {accounts[acc_id].balance}")
    else:
        print("Account not found.")
