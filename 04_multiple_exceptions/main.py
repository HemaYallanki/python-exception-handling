def process_item(data: dict, key: str, divisor_str: str):
    print(f"Processing key='{key}', divisor='{divisor_str}':")
    try:
        raw_num = data[key]
        divisor = int(divisor_str)
        result = raw_num / divisor
    except KeyError as e:
        print(f"  Missing key in data: {e}")
    except ValueError:
        print(f"  Divisor '{divisor_str}' is not a valid integer.")
    except ZeroDivisionError:
        print("  Cannot divide by zero.")
    except TypeError as e:
        print(f"  Incompatible value type: {e}")
    else:
        print(f"  Result = {result}")
    finally:
        print()


def parse_and_lookup(mapping: dict, key: str, index: int):
    try:
        value = mapping[key]
        return value[index]
    except (KeyError, IndexError, TypeError) as e:
        print(f"Lookup failed ({type(e).__name__}): {e}")
        return None


def demo_specific_before_general():
    print("--- Specific before general ---")
    try:
        _ = 1 / 0
    except ZeroDivisionError:
        print("  Caught specific ZeroDivisionError first.")
    except ArithmeticError:
        print("  Caught parent ArithmeticError.")
    except Exception:
        print("  Caught fallback Exception.")
    print()


def demo_exception_groups():
    print("--- ExceptionGroup with except* ---")
    try:
        raise ExceptionGroup(
            "Multiple validation errors",
            [
                ValueError("Invalid email format"),
                TypeError("Age must be an integer"),
                ValueError("Password too short"),
            ],
        )
    except* ValueError as eg:
        print(f"  Handled {len(eg.exceptions)} ValueError(s): {[str(e) for e in eg.exceptions]}")
    except* TypeError as eg:
        print(f"  Handled {len(eg.exceptions)} TypeError(s): {[str(e) for e in eg.exceptions]}")


if __name__ == "__main__":
    sample_data = {"score": 100, "bad_score": "high"}

    process_item(sample_data, "score", "4")
    process_item(sample_data, "missing", "2")
    process_item(sample_data, "score", "abc")
    process_item(sample_data, "score", "0")
    process_item(sample_data, "bad_score", "2")

    print("--- Tuple except ---")
    items = {"letters": ["a", "b", "c"], "count": 42}
    print("Valid:", parse_and_lookup(items, "letters", 1))
    parse_and_lookup(items, "unknown", 0)
    parse_and_lookup(items, "letters", 9)
    parse_and_lookup(items, "count", 0)
    print()

    demo_specific_before_general()
    demo_exception_groups()

# Output:
# Processing key='score', divisor='4':
#   Result = 25.0
#
# Processing key='missing', divisor='2':
#   Missing key in data: 'missing'
#
# Processing key='score', divisor='abc':
#   Divisor 'abc' is not a valid integer.
#
# Processing key='score', divisor='0':
#   Cannot divide by zero.
#
# Processing key='bad_score', divisor='2':
#   Incompatible value type: unsupported operand type(s) for /: 'str' and 'int'
#
# --- Tuple except ---
# Valid: b
# Lookup failed (KeyError): 'unknown'
# Lookup failed (IndexError): list index out of range
# Lookup failed (TypeError): 'int' object is not subscriptable
#
# --- Specific before general ---
#   Caught specific ZeroDivisionError first.
#
# --- ExceptionGroup with except* ---
#   Handled 2 ValueError(s): ['Invalid email format', 'Password too short']
#   Handled 1 TypeError(s): ['Age must be an integer']
