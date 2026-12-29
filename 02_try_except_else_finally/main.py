def divide_numbers(a: float, b: float) -> float | None:
    print(f"Dividing {a} by {b}:")
    result = None
    try:
        result = a / b
    except ZeroDivisionError:
        print("  [except] Cannot divide by zero.")
    except TypeError as e:
        print(f"  [except] Invalid types provided: {e}")
    else:
        print(f"  [else] Division succeeded! Result = {result}")
    finally:
        print("  [finally] Cleanup / end of division attempt.\n")
    return result


def demo_finally_with_return() -> str:
    print("--- finally with return ---")
    try:
        print("  [try] Returning early...")
        return "value_from_try"
    finally:
        print("  [finally] This still runs before returning!")


def demo_try_finally_cleanup():
    print("\n--- try / finally resource cleanup ---")
    resource_open = False
    try:
        resource_open = True
        print("  [try] Resource opened.")
        raise RuntimeError("Simulated processing failure")
    except RuntimeError as e:
        print(f"  [except] Handled error: {e}")
    finally:
        if resource_open:
            resource_open = False
            print("  [finally] Resource safely closed.")


if __name__ == "__main__":
    divide_numbers(10, 2)
    divide_numbers(10, 0)
    divide_numbers("10", 2)

    returned = demo_finally_with_return()
    print(f"  Caller received: {returned}")

    demo_try_finally_cleanup()

# Output:
# Dividing 10 by 2:
#   [else] Division succeeded! Result = 5.0
#   [finally] Cleanup / end of division attempt.
#
# Dividing 10 by 0:
#   [except] Cannot divide by zero.
#   [finally] Cleanup / end of division attempt.
#
# Dividing 10 by 2:
#   [except] Invalid types provided: unsupported operand type(s) for /: 'str' and 'int'
#   [finally] Cleanup / end of division attempt.
#
# --- finally with return ---
#   [try] Returning early...
#   [finally] This still runs before returning!
#   Caller received: value_from_try
#
# --- try / finally resource cleanup ---
#   [try] Resource opened.
#   [except] Handled error: Simulated processing failure
#   [finally] Resource safely closed.
