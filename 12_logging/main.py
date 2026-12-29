import logging
import tempfile
from pathlib import Path


def configure_logger(log_file: Path) -> logging.Logger:
    logger = logging.getLogger("exception_demo")
    logger.setLevel(logging.DEBUG)
    logger.handlers.clear()

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    return logger


def process_orders(logger: logging.Logger, orders: list[dict]) -> None:
    logger.info("Starting batch processing for %d order(s).", len(orders))

    for order in orders:
        order_id = order.get("id", "UNKNOWN")
        try:
            total = order["amount"] / order["quantity"]
            logger.debug("Order %s unit price calculated: %.2f", order_id, total)
        except KeyError as e:
            logger.warning("Order %s is missing field %s; skipping.", order_id, e)
        except ZeroDivisionError:
            logger.exception("Order %s has zero quantity; cannot compute unit price.", order_id)
        except TypeError as e:
            logger.error("Order %s has invalid types (%s).", order_id, e, exc_info=True)
        else:
            logger.info("Order %s processed successfully (unit price=%.2f).", order_id, total)

    logger.info("Batch processing completed.")


if __name__ == "__main__":
    print("=== Logging Exceptions Demo ===\n")
    with tempfile.TemporaryDirectory() as tmp:
        log_path = Path(tmp) / "app.log"
        logger = configure_logger(log_path)

        sample_orders = [
            {"id": "ORD-1", "amount": 100.0, "quantity": 4},
            {"id": "ORD-2", "amount": 50.0},
            {"id": "ORD-3", "amount": 75.0, "quantity": 0},
            {"id": "ORD-4", "amount": "invalid", "quantity": 2},
        ]

        process_orders(logger, sample_orders)

        for handler in list(logger.handlers):
            handler.close()
            logger.removeHandler(handler)

        print(f"\n--- File log excerpt ({log_path.name}, includes DEBUG & tracebacks) ---")
        lines = log_path.read_text(encoding="utf-8").splitlines()
        print(f"Total lines written to log file: {len(lines)}")
        for line in lines[:5]:
            print(" ", line)

# Output:
# === Logging Exceptions Demo ===
#
#
# --- File log excerpt (app.log, includes DEBUG & tracebacks) ---
# Total lines written to log file: 17
#   2026-12-29 23:19:32 | INFO     | exception_demo | Starting batch processing for 4 order(s).
#   2026-12-29 23:19:32 | DEBUG    | exception_demo | Order ORD-1 unit price calculated: 25.00
#   2026-12-29 23:19:32 | INFO     | exception_demo | Order ORD-1 processed successfully (unit price=25.00).
#   2026-12-29 23:19:32 | WARNING  | exception_demo | Order ORD-2 is missing field 'quantity'; skipping.
#   2026-12-29 23:19:32 | ERROR    | exception_demo | Order ORD-3 has zero quantity; cannot compute unit price.
# 2026-12-29 23:19:32 | INFO     | exception_demo | Starting batch processing for 4 order(s).
# 2026-12-29 23:19:32 | INFO     | exception_demo | Order ORD-1 processed successfully (unit price=25.00).
# 2026-12-29 23:19:32 | WARNING  | exception_demo | Order ORD-2 is missing field 'quantity'; skipping.
# 2026-12-29 23:19:32 | ERROR    | exception_demo | Order ORD-3 has zero quantity; cannot compute unit price.
# Traceback (most recent call last):
#   File "C:\python\python-exception-handling\12_logging\main.py", line 35, in process_orders
#     total = order["amount"] / order["quantity"]
#             ~~~~~~~~~~~~~~~~^~~~~~~~~~~~~~~~~~~
# ZeroDivisionError: float division by zero
# 2026-12-29 23:19:32 | ERROR    | exception_demo | Order ORD-4 has invalid types (unsupported operand type(s) for /: 'str' and 'int').
# Traceback (most recent call last):
#   File "C:\python\python-exception-handling\12_logging\main.py", line 35, in process_orders
#     total = order["amount"] / order["quantity"]
#             ~~~~~~~~~~~~~~~~^~~~~~~~~~~~~~~~~~~
# TypeError: unsupported operand type(s) for /: 'str' and 'int'
# 2026-12-29 23:19:32 | INFO     | exception_demo | Batch processing completed.
