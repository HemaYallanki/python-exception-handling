def demo_builtin_exceptions():
    examples = []

    try:
        int("not_a_number")
    except ValueError as e:
        examples.append(("ValueError", e))

    try:
        _ = "age: " + 25
    except TypeError as e:
        examples.append(("TypeError", e))

    try:
        _ = 100 / 0
    except ZeroDivisionError as e:
        examples.append(("ZeroDivisionError", e))

    try:
        nums = [10, 20, 30]
        _ = nums[5]
    except IndexError as e:
        examples.append(("IndexError", e))

    try:
        user = {"name": "Alice"}
        _ = user["email"]
    except KeyError as e:
        examples.append(("KeyError", e))

    try:
        text = "hello"
        text.non_existent_method()
    except AttributeError as e:
        examples.append(("AttributeError", e))

    try:
        _ = undefined_variable
    except NameError as e:
        examples.append(("NameError", e))

    try:
        with open("this_file_does_not_exist.txt", "r", encoding="utf-8"):
            pass
    except FileNotFoundError as e:
        examples.append(("FileNotFoundError", e))

    try:
        import some_nonexistent_module_xyz
    except ModuleNotFoundError as e:
        examples.append(("ModuleNotFoundError", e))

    try:
        it = iter([1])
        next(it)
        next(it)
    except StopIteration as e:
        examples.append(("StopIteration", repr(e)))

    print("=== Common Built-in Exceptions ===")
    for name, err in examples:
        print(f"- {name}: {err}")


def demo_exception_hierarchy():
    print("\n=== Exception Hierarchy Checks ===")
    print("ZeroDivisionError is ArithmeticError:", issubclass(ZeroDivisionError, ArithmeticError))
    print("KeyError is LookupError:", issubclass(KeyError, LookupError))
    print("IndexError is LookupError:", issubclass(IndexError, LookupError))
    print("FileNotFoundError is OSError:", issubclass(FileNotFoundError, OSError))
    print("ModuleNotFoundError is ImportError:", issubclass(ModuleNotFoundError, ImportError))
    print("ValueError is Exception:", issubclass(ValueError, Exception))
    print(
        "KeyboardInterrupt is BaseException (not Exception):",
        issubclass(KeyboardInterrupt, BaseException) and not issubclass(KeyboardInterrupt, Exception),
    )


if __name__ == "__main__":
    demo_builtin_exceptions()
    demo_exception_hierarchy()

# Output:
# === Common Built-in Exceptions ===
# - ValueError: invalid literal for int() with base 10: 'not_a_number'
# - TypeError: can only concatenate str (not "int") to str
# - ZeroDivisionError: division by zero
# - IndexError: list index out of range
# - KeyError: 'email'
# - AttributeError: 'str' object has no attribute 'non_existent_method'
# - NameError: name 'undefined_variable' is not defined
# - FileNotFoundError: [Errno 2] No such file or directory: 'this_file_does_not_exist.txt'
# - ModuleNotFoundError: No module named 'some_nonexistent_module_xyz'
# - StopIteration: StopIteration()
#
# === Exception Hierarchy Checks ===
# ZeroDivisionError is ArithmeticError: True
# KeyError is LookupError: True
# IndexError is LookupError: True
# FileNotFoundError is OSError: True
# ModuleNotFoundError is ImportError: True
# ValueError is Exception: True
# KeyboardInterrupt is BaseException (not Exception): True
