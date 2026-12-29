class BankError(Exception):
    pass


class InvalidAmountError(BankError):
    pass


class InsufficientBalanceError(BankError):
    pass


class AccountFrozenError(BankError):
    pass


class BankAccount:
    def __init__(self, owner: str, initial_balance: float = 0.0):
        if not owner.strip():
            raise ValueError("Account owner name cannot be empty.")
        self.owner = owner.strip()
        self._balance = 0.0
        self.is_frozen = False
        self.balance = initial_balance

    @property
    def balance(self) -> float:
        return self._balance

    @balance.setter
    def balance(self, value: float) -> None:
        if value < 0:
            raise InvalidAmountError(f"Balance cannot be negative (got {value:.2f}).")
        self._balance = float(value)

    def _ensure_active(self) -> None:
        if self.is_frozen:
            raise AccountFrozenError(f"Account for '{self.owner}' is frozen.")

    def deposit(self, amount: float) -> float:
        self._ensure_active()
        if amount <= 0:
            raise InvalidAmountError(f"Deposit amount must be positive (got {amount:.2f}).")
        self._balance += amount
        return self._balance

    def withdraw(self, amount: float) -> float:
        self._ensure_active()
        if amount <= 0:
            raise InvalidAmountError(f"Withdrawal amount must be positive (got {amount:.2f}).")
        if amount > self._balance:
            raise InsufficientBalanceError(
                f"Cannot withdraw {amount:.2f}; current balance is {self._balance:.2f}."
            )
        self._balance -= amount
        return self._balance

    def freeze(self) -> None:
        self.is_frozen = True


class TransactionGuard:
    def __init__(self, account: BankAccount):
        self.account = account
        self._snapshot = 0.0

    def __enter__(self) -> BankAccount:
        self._snapshot = self.account.balance
        return self.account

    def __exit__(self, exc_type, exc_val, exc_tb) -> bool:
        if exc_type is not None:
            self.account.balance = self._snapshot
            print(f"  [rollback] Reverted balance to {self._snapshot:.2f} due to {exc_type.__name__}: {exc_val}")
            return False
        return False


if __name__ == "__main__":
    print("=== OOP Exception Handling Demo ===")

    print("\n--- 1. Invalid account creation ---")
    try:
        BankAccount("", 100)
    except ValueError as e:
        print(f"  Caught ValueError: {e}")

    account = BankAccount("Alice", 500.0)
    print(f"\nCreated account for {account.owner} with balance {account.balance:.2f}")

    print("\n--- 2. Method invariant checks ---")
    for action in (
        lambda: account.deposit(-50),
        lambda: account.withdraw(1000),
    ):
        try:
            action()
        except BankError as e:
            print(f"  Caught {type(e).__name__}: {e}")

    print("\n--- 3. Context manager rollback ---")
    try:
        with TransactionGuard(account) as acc:
            acc.withdraw(100)
            print(f"  Mid-transaction balance: {acc.balance:.2f}")
            acc.withdraw(999)
    except InsufficientBalanceError:
        print(f"  Final balance after rollback: {account.balance:.2f}")

    print("\n--- 4. Frozen account ---")
    account.freeze()
    try:
        account.deposit(100)
    except AccountFrozenError as e:
        print(f"  Caught AccountFrozenError: {e}")

# Output:
# === OOP Exception Handling Demo ===
#
# --- 1. Invalid account creation ---
#   Caught ValueError: Account owner name cannot be empty.
#
# Created account for Alice with balance 500.00
#
# --- 2. Method invariant checks ---
#   Caught InvalidAmountError: Deposit amount must be positive (got -50.00).
#   Caught InsufficientBalanceError: Cannot withdraw 1000.00; current balance is 500.00.
#
# --- 3. Context manager rollback ---
#   Mid-transaction balance: 400.00
#   [rollback] Reverted balance to 500.00 due to InsufficientBalanceError: Cannot withdraw 999.00; current balance is 400.00.
#   Final balance after rollback: 500.00
#
# --- 4. Frozen account ---
#   Caught AccountFrozenError: Account for 'Alice' is frozen.
