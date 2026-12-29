from functools import wraps
from typing import Callable, TypeVar

T = TypeVar("T")


def parse_price(raw_price: str) -> float:
    price = float(raw_price)
    if price < 0:
        raise ValueError("Price cannot be negative")
    return price


def apply_discount(raw_price: str, discount_pct: float) -> float:
    price = parse_price(raw_price)
    if not (0 <= discount_pct <= 100):
        raise ValueError("Discount must be between 0 and 100")
    return price * (1 - discount_pct / 100)


def checkout(raw_price: str, discount_pct: float) -> None:
    try:
        final_price = apply_discount(raw_price, discount_pct)
    except ValueError as e:
        print(f"  Checkout failed for '{raw_price}' ({discount_pct}% off): {e}")
    else:
        print(f"  Checkout succeeded! Final price: ${final_price:.2f}")


def safe_divide(a: float, b: float, default: float | None = None) -> float | None:
    try:
        return a / b
    except (ZeroDivisionError, TypeError):
        return default


def retry(max_attempts: int = 3, exceptions: tuple[type[Exception], ...] = (Exception,)):
    def decorator(func: Callable[..., T]) -> Callable[..., T]:
        @wraps(func)
        def wrapper(*args, **kwargs) -> T:
            last_error: Exception | None = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_error = e
                    print(f"  [retry] Attempt {attempt}/{max_attempts} failed: {e}")
            assert last_error is not None
            raise last_error

        return wrapper

    return decorator


_call_count = 0


@retry(max_attempts=3, exceptions=(ConnectionError,))
def unstable_fetch() -> str:
    global _call_count
    _call_count += 1
    if _call_count < 3:
        raise ConnectionError("Temporary network glitch")
    return "Data fetched successfully!"


if __name__ == "__main__":
    print("--- 1. Propagation through call stack ---")
    checkout("100", 20)
    checkout("-10", 10)
    checkout("free", 10)
    checkout("50", 150)

    print("\n--- 2. Safe helper function ---")
    print("  safe_divide(10, 2) =", safe_divide(10, 2))
    print("  safe_divide(10, 0, default=0.0) =", safe_divide(10, 0, default=0.0))
    print("  safe_divide(10, 'x') =", safe_divide(10, "x"))

    print("\n--- 3. Retry decorator ---")
    result = unstable_fetch()
    print(f"  Result: {result}")

# Output:
# --- 1. Propagation through call stack ---
#   Checkout succeeded! Final price: $80.00
#   Checkout failed for '-10' (10% off): Price cannot be negative
#   Checkout failed for 'free' (10% off): could not convert string to float: 'free'
#   Checkout failed for '50' (150% off): Discount must be between 0 and 100
#
# --- 2. Safe helper function ---
#   safe_divide(10, 2) = 5.0
#   safe_divide(10, 0, default=0.0) = 0.0
#   safe_divide(10, 'x') = None
#
# --- 3. Retry decorator ---
#   [retry] Attempt 1/3 failed: Temporary network glitch
#   [retry] Attempt 2/3 failed: Temporary network glitch
#   Result: Data fetched successfully!
