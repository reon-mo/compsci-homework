class BankAccount:
    # Challenge 3: Class variables (shared across all instances)
    bank_name = "IB Global Bank"    
    total_accounts = 0

    def __init__(self, holder_name: str, account_number: str, starting_balance: float = 0.0, account_type: str = "Checking"):
        # Challenge 4: Instance attributes
        self.holder_name = holder_name
        self.account_number = account_number
        self.account_type = account_type
        
        # Challenge 5: Protected attribute for encapsulation
        self._balance = 0.0
        # Using the property setter to enforce non-negative validation on startup
        self.balance = starting_balance 
        
        # Challenge 2.3: Transaction tracking
        self._transactions = []
        if self._balance > 0:
            self._transactions.append(f"Initial deposit: +${self._balance:.2f}")

        # Increment shared class counter
        BankAccount.total_accounts += 1

    # Challenge 5: Controlled access via @property
    @property
    def balance(self) -> float:
        return self._balance

    @balance.setter
    def balance(self, new_balance: float):
        if new_balance < 0:
            print(f"[{self.account_number}] Error: Balance cannot be negative. Setting/keeping at ${self._balance:.2f}.")
        else:
            self._balance = float(new_balance)

    # Challenge 4: Core methods
    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            print(f"[{self.account_number}] Error: Deposit amount must be positive.")
            return False
        
        self.balance += amount

class Transaction:
    def __init__(self, holder_name: str, balance: float = 0, interest_rate: float = 0.02, withdraw: float = 0, deposit: float = 0):
       super().__init__(holder_name, balance)
       self.interest_rate = interest_rate
       self.withdraw = withdraw
       self.deposit = deposit

    def add_interest(self):
        interest = self.balance * self.interest_rate
        self.balance += interest
        self._transactions.append(f"Interest added: +${interest:.2f} | Balance: ${self._balance:.2f}")
        
class SavingsAccount(BankAccount):
    def __init__(self, holder_name: str, account_number: str, starting_balance: float = 0.0, account_type: str = "Checking"):
        self.holder_name = holder_name
        self.account_number = account_number
        self.account_type = account_type    
        self._balance = 0.0
        self.balance = starting_balance 
        self._transactions = []
        if self._balance > 0:
            self._transactions.append(f"Initial deposit: +${self._balance:.2f}")   

    def withdraw(self, amount: float) -> bool:
        if amount <= 0:
            print(f"[{self.account_number}] Error: Withdrawal amount must be positive.")
            return False
        if amount > self._balance:
            print(f"[{self.account_number}] Error: Insufficient funds for ${amount:.2f} withdrawal.")
            return False
        
        self.balance -= amount
        self._transactions.append(f"Withdrew: -${amount:.2f} | Balance: ${self._balance:.2f}")
        return True

    def get_transaction_history(self):
        return self._transactions

class CheckingAccount(BankAccount):
    def __init__(self, holder_name: str, account_number: str, starting_balance: float = 0.0, account_type: str = "Checking"):
        self.holder_name = holder_name
        self.account_number = account_number
        self.account_type = account_type    
        self._balance = 0.0
        self.balance = starting_balance 
        self._transactions = []

    # Challenge 3: Class method
    @classmethod
    def get_total_accounts(cls) -> int:
        return cls.total_accounts

    def withdraw(self, amount: float) -> bool:
        if amount <= 0:
            print(f"[{self.account_number}] Error: Withdrawal amount must be positive.")
            return False
        if amount > self._balance:
            print(f"[{self.account_number}] Error: Insufficient funds for ${amount:.2f} withdrawal.")
            return False
        
        self.balance -= amount
        self._transactions.append(f"Withdrew: -${amount:.2f} | Balance: ${self._balance:.2f}")
        return True

# --- Challenge 4.3: Test Script ---
if __name__ == "__main__":
    print(f"Welcome to {BankAccount.bank_name}\n")

    # Instantiate 3 accounts (including one testing negative starting balance protection)
    acc1 = BankAccount("Alice Smith", "ACC-001", 500.00, "Savings")
    acc2 = BankAccount("Bob Jones", "ACC-002", -100.00, "Checking")  # Triggers validation
    acc3 = BankAccount("Charlie Brown", "ACC-003", 1200.50, "Checking")

    print(f"\nTotal accounts created: {BankAccount.get_total_accounts()}\n")

    # Perform valid and invalid operations
    acc1.deposit(250.00)
    acc1.withdraw(100.00)
    acc1.withdraw(1000.00)  # Fails: insufficient funds

    acc2.deposit(300.00)
    acc2.withdraw(50.00)

    acc3.deposit(-20.00)    # Fails: negative deposit

    # Print final balances and transaction logs
    print("\n--- Final Account Summaries ---")
    for acc in [acc1, acc2, acc3]:
        print(f"Account: {acc.account_number} | Holder: {acc.holder_name} ({acc.account_type}) | Balance: ${acc.balance:.2f}")
        for record in acc.get_transaction_history():
            print(f"   - {record}")
