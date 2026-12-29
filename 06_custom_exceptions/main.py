class AppError(Exception):
    def __init__(self, message: str, error_code: str = "APP_ERROR"):
        super().__init__(message)
        self.message = message
        self.error_code = error_code

    def __str__(self) -> str:
        return f"[{self.error_code}] {self.message}"


class ValidationError(AppError):
    def __init__(self, field: str, reason: str):
        super().__init__(f"Invalid '{field}': {reason}", error_code="VALIDATION_ERROR")
        self.field = field
        self.reason = reason


class InsufficientFundsError(AppError):
    def __init__(self, balance: float, amount: float):
        super().__init__(
            f"Cannot withdraw {amount:.2f}; available balance is {balance:.2f}",
            error_code="INSUFFICIENT_FUNDS",
        )
        self.balance = balance
        self.amount = amount


class ResourceNotFoundError(AppError):
    def __init__(self, resource: str, identifier: str | int):
        super().__init__(
            f"{resource} with ID '{identifier}' was not found",
            error_code="NOT_FOUND",
        )
        self.resource = resource
        self.identifier = identifier


def register_user(username: str, age: int) -> dict:
    if not username or len(username) < 3:
        raise ValidationError("username", "must be at least 3 characters long")
    if age < 18:
        raise ValidationError("age", "user must be at least 18 years old")
    return {"username": username, "age": age}


def withdraw(balance: float, amount: float) -> float:
    if amount <= 0:
        raise ValidationError("amount", "must be greater than zero")
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount


def find_user(users: dict[int, str], user_id: int) -> str:
    if user_id not in users:
        raise ResourceNotFoundError("User", user_id)
    return users[user_id]


if __name__ == "__main__":
    print("=== Custom Exceptions Demo ===")

    try:
        register_user("ab", 16)
    except ValidationError as e:
        print(f"Caught ValidationError: {e} (field={e.field})")

    try:
        withdraw(balance=250.0, amount=400.0)
    except InsufficientFundsError as e:
        shortfall = e.amount - e.balance
        print(f"Caught InsufficientFundsError: {e} (shortfall={shortfall:.2f})")

    try:
        find_user({1: "Alice", 2: "Bob"}, user_id=99)
    except ResourceNotFoundError as e:
        print(f"Caught ResourceNotFoundError: {e}")

    print("\n--- Catching via AppError base class ---")
    actions = [
        lambda: register_user("alice", 15),
        lambda: withdraw(100.0, 500.0),
        lambda: find_user({}, 42),
    ]
    for action in actions:
        try:
            action()
        except AppError as e:
            print(f"Handled domain error -> code={e.error_code}, msg={e.message}")

# Output:
# === Custom Exceptions Demo ===
# Caught ValidationError: [VALIDATION_ERROR] Invalid 'username': must be at least 3 characters long (field=username)
# Caught InsufficientFundsError: [INSUFFICIENT_FUNDS] Cannot withdraw 400.00; available balance is 250.00 (shortfall=150.00)
# Caught ResourceNotFoundError: [NOT_FOUND] User with ID '99' was not found
#
# --- Catching via AppError base class ---
# Handled domain error -> code=VALIDATION_ERROR, msg=Invalid 'age': user must be at least 18 years old
# Handled domain error -> code=INSUFFICIENT_FUNDS, msg=Cannot withdraw 500.00; available balance is 100.00
# Handled domain error -> code=NOT_FOUND, msg=User with ID '42' was not found
