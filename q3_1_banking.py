# Name: Aditi Rathore
# Roll Number: 10071
# Unit: 3
# Question Number: 3.1 - Multi-Account Banking Application
from datetime import datetime


class BankAccount:
    total_accounts = 0          # class variables
    interest_rate = 4.0         # percent per annum

    def __init__(self, acc_no, holder, balance=0.0, overdraft_limit=0.0):
        if not BankAccount.validate_account_number(acc_no):
            raise ValueError("Account number must be 8-12 digits.")
        self._acc_no = acc_no                  # protected
        self.holder = holder
        self.__balance = float(balance)        # private
        self.overdraft_limit = overdraft_limit
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", balance)

    # ---- helpers ----
    def _log(self, kind, amount):
        self.history.append(
            (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), kind, amount, self.__balance))

    @property
    def acc_no(self):
        return self._acc_no

    def get_balance(self):
        return self.__balance

    # ---- operations ----
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if self.__balance - amount < -self.overdraft_limit:   # overdraft protection
            raise ValueError("Insufficient funds (overdraft limit exceeded).")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = (self.history[-1][0], f"TRANSFER OUT -> {other.acc_no}", amount, self.__balance)
        other.history[-1] = (other.history[-1][0], f"TRANSFER IN <- {self.acc_no}", amount, other.get_balance())

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100
        self.__balance += interest
        self._log("INTEREST", interest)

    def statement(self):
        print(f"\nStatement for {self.holder} (A/C {self._acc_no})")
        for t in self.history:
            print(f"  {t[0]} | {t[1]:<28} | {t[2]:>10.2f} | Bal: {t[3]:>10.2f}")

    def __str__(self):
        return f"{self.holder} | A/C {self._acc_no} | Balance: {self.__balance:.2f}"

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(acc_no):
        return acc_no.isdigit() and 8 <= len(acc_no) <= 12


accounts = {}


def get_account(prompt="Enter account number: "):
    acc = accounts.get(input(prompt).strip())
    if acc is None:
        raise KeyError("Account not found.")
    return acc


def main():
    while True:
        print("\n=== BANK MENU ===")
        print("1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Balance")
        print("6.Statement 7.Set interest rate 8.Add interest 9.List all 0.Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                no = input("Account number (8-12 digits): ").strip()
                name = input("Holder name: ").strip()
                bal = float(input("Opening balance: "))
                od = float(input("Overdraft limit (0 for none): "))
                accounts[no] = BankAccount(no, name, bal, od)
                print("Account created.")
            elif ch == "2":
                get_account().deposit(float(input("Amount: ")))
                print("Deposited.")
            elif ch == "3":
                get_account().withdraw(float(input("Amount: ")))
                print("Withdrawn.")
            elif ch == "4":
                src = get_account("From account: ")
                dst = get_account("To account: ")
                src.transfer(dst, float(input("Amount: ")))
                print("Transferred.")
            elif ch == "5":
                print(get_account())
            elif ch == "6":
                get_account().statement()
            elif ch == "7":
                BankAccount.set_interest_rate(float(input("New rate %: ")))
                print("Interest rate set to", BankAccount.interest_rate)
            elif ch == "8":
                get_account().add_interest()
                print("Interest added.")
            elif ch == "9":
                for a in accounts.values():
                    print(a)
                print("Total accounts:", BankAccount.total_accounts)
            elif ch == "0":
                break
            else:
                print("Invalid choice.")
        except (ValueError, KeyError) as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
