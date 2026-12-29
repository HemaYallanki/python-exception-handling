def demo_zero_division():
    print("--- 1. ZeroDivisionError Handling ---")
    a = 10
    b = 0

    try:
        result = a / b
        print(f"Result is {result}")
    except ZeroDivisionError:
        print("Cannot divide a number by zero")

    print("Program completed\n")


def demo_type_error():
    print("--- 2. TypeError Handling ---")
    try:
        a = "10"
        b = 20
        result = a + b
        print(result)
    except TypeError as e:
        print(f"Type error occurred: {e}")

    print("Program completed\n")


def demo_value_error():
    print("--- 3. ValueError Handling ---")
    raw_value = "abc"
    try:
        number = int(raw_value)
        print(f"Converted number: {number}")
    except ValueError as e:
        print(f"Invalid integer '{raw_value}': {e}")

    print("Program completed\n")


def demo_exception_details():
    print("--- 4. Exception Details ---")
    try:
        items = [1, 2, 3]
        print(items[10])
    except Exception as e:
        print(f"Exception type: {type(e).__name__}")
        print(f"Exception message: {e}")

    print("Program completed")


if __name__ == "__main__":
    demo_zero_division()
    demo_type_error()
    demo_value_error()
    demo_exception_details()

# Output:
# --- 1. ZeroDivisionError Handling ---
# Cannot divide a number by zero
# Program completed
#
# --- 2. TypeError Handling ---
# Type error occurred: can only concatenate str (not "int") to str
# Program completed
#
# --- 3. ValueError Handling ---
# Invalid integer 'abc': invalid literal for int() with base 10: 'abc'
# Program completed
#
# --- 4. Exception Details ---
# Exception type: IndexError
# Exception message: list index out of range
# Program completed
