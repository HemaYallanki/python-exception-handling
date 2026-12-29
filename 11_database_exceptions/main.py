import sqlite3


def setup_database(conn: sqlite3.Connection) -> None:
    with conn:
        conn.execute(
            """
            CREATE TABLE users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL
            )
            """
        )


def create_user(conn: sqlite3.Connection, email: str | None, name: str | None) -> bool:
    try:
        conn.execute(
            "INSERT INTO users (email, name) VALUES (?, ?)",
            (email, name),
        )
        conn.commit()
        print(f"  [OK] Inserted user: {name} <{email}>")
        return True
    except sqlite3.IntegrityError as e:
        conn.rollback()
        print(f"  [IntegrityError] Constraint violation (rolled back): {e}")
    except sqlite3.OperationalError as e:
        conn.rollback()
        print(f"  [OperationalError] Database operation failed: {e}")
    except sqlite3.Error as e:
        conn.rollback()
        print(f"  [sqlite3.Error] Unexpected DB error: {e}")
    return False


def demo_database_exceptions():
    conn: sqlite3.Connection | None = None
    try:
        conn = sqlite3.connect(":memory:")
        setup_database(conn)

        print("--- 1. Valid insert ---")
        create_user(conn, "alice@example.com", "Alice")

        print("\n--- 2. Duplicate UNIQUE key (IntegrityError) ---")
        create_user(conn, "alice@example.com", "Alice Clone")

        print("\n--- 3. NOT NULL violation (IntegrityError) ---")
        create_user(conn, None, "No Email")

        print("\n--- 4. Missing table (OperationalError) ---")
        try:
            conn.execute("SELECT * FROM nonexistent_table")
        except sqlite3.OperationalError as e:
            print(f"  [OperationalError] {e}")

        print("\n--- 5. Wrong parameter binding count (ProgrammingError) ---")
        try:
            conn.execute("SELECT * FROM users WHERE email = ?", ("a", "b"))
        except sqlite3.ProgrammingError as e:
            print(f"  [ProgrammingError] {e}")

        print("\n--- 6. Verifying table state after rollbacks ---")
        rows = conn.execute("SELECT id, email, name FROM users").fetchall()
        print(f"  Stored users ({len(rows)}): {rows}")
    finally:
        if conn is not None:
            conn.close()
            print("\n  [finally] Database connection closed.")


if __name__ == "__main__":
    print("=== Database Exception Handling Demo (SQLite) ===")
    demo_database_exceptions()

# Output:
# === Database Exception Handling Demo (SQLite) ===
# --- 1. Valid insert ---
#   [OK] Inserted user: Alice <alice@example.com>
#
# --- 2. Duplicate UNIQUE key (IntegrityError) ---
#   [IntegrityError] Constraint violation (rolled back): UNIQUE constraint failed: users.email
#
# --- 3. NOT NULL violation (IntegrityError) ---
#   [IntegrityError] Constraint violation (rolled back): NOT NULL constraint failed: users.email
#
# --- 4. Missing table (OperationalError) ---
#   [OperationalError] no such table: nonexistent_table
#
# --- 5. Wrong parameter binding count (ProgrammingError) ---
#   [ProgrammingError] Incorrect number of bindings supplied. The current statement uses 1, and there are 2 supplied.
#
# --- 6. Verifying table state after rollbacks ---
#   Stored users (1): [(1, 'alice@example.com', 'Alice')]
#
#   [finally] Database connection closed.
