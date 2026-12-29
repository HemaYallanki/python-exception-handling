def set_age(age: int) -> int:
    if not isinstance(age, int) or isinstance(age, bool):
        raise TypeError(f"Age must be an int, got {type(age).__name__}")
    if age < 0 or age > 150:
        raise ValueError(f"Age must be between 0 and 150, got {age}")
    return age


def load_port(raw_port: str) -> int:
    try:
        port = int(raw_port)
        if not (1 <= port <= 65535):
            raise ValueError(f"Port {port} out of valid range (1-65535)")
        return port
    except ValueError as e:
        print(f"  [logger] Failed to parse port '{raw_port}': {e}")
        raise


def parse_config_timeout(config: dict) -> float:
    try:
        return float(config["timeout"])
    except KeyError as e:
        raise RuntimeError("Missing required 'timeout' setting") from e
    except ValueError as e:
        raise RuntimeError("Invalid numeric value for 'timeout'") from e


def get_user_friendly_value(raw: str) -> int:
    try:
        return int(raw)
    except ValueError:
        raise ValueError(f"'{raw}' is not a valid whole number") from None


def demo_add_note():
    try:
        err = ValueError("Payment declined")
        err.add_note("Order ID: ORD-10042")
        err.add_note("Attempt: 2 of 3")
        raise err
    except ValueError as e:
        print(f"  Caught: {e}")
        print(f"  Notes: {getattr(e, '__notes__', [])}")


if __name__ == "__main__":
    print("--- 1. Explicit validation with raise ---")
    for test_age in (25, -5, "twenty"):
        try:
            print(f"  Accepted age: {set_age(test_age)}")
        except (TypeError, ValueError) as e:
            print(f"  Rejected ({type(e).__name__}): {e}")

    print("\n--- 2. Re-raising with bare `raise` ---")
    try:
        load_port("99999")
    except ValueError as e:
        print(f"  [caller] Received re-raised error: {e}")

    print("\n--- 3. Exception chaining (`raise ... from e`) ---")
    try:
        parse_config_timeout({})
    except RuntimeError as e:
        print(f"  Caught: {e} | __cause__: {repr(e.__cause__)}")

    print("\n--- 4. Clean error (`raise ... from None`) ---")
    try:
        get_user_friendly_value("abc")
    except ValueError as e:
        print(f"  Caught: {e} | __cause__: {e.__cause__}")

    print("\n--- 5. Adding notes (`add_note`) ---")
    demo_add_note()

# Output:
# --- 1. Explicit validation with raise ---
#   Accepted age: 25
#   Rejected (ValueError): Age must be between 0 and 150, got -5
#   Rejected (TypeError): Age must be an int, got str
#
# --- 2. Re-raising with bare `raise` ---
#   [logger] Failed to parse port '99999': Port 99999 out of valid range (1-65535)
#   [caller] Received re-raised error: Port 99999 out of valid range (1-65535)
#
# --- 3. Exception chaining (`raise ... from e`) ---
#   Caught: Missing required 'timeout' setting | __cause__: KeyError('timeout')
#
# --- 4. Clean error (`raise ... from None`) ---
#   Caught: 'abc' is not a valid whole number | __cause__: None
#
# --- 5. Adding notes (`add_note`) ---
#   Caught: Payment declined
#   Notes: ['Order ID: ORD-10042', 'Attempt: 2 of 3']
