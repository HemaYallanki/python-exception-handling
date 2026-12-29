import json
import tempfile
from pathlib import Path


def read_text_safely(path: Path) -> str | None:
    try:
        with path.open("r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"  [FileNotFoundError] File does not exist: {path.name}")
    except IsADirectoryError:
        print(f"  [IsADirectoryError] Expected a file, got a directory: {path.name}")
    except PermissionError:
        print(f"  [PermissionError] Permission denied: {path.name}")
    except UnicodeDecodeError as e:
        print(f"  [UnicodeDecodeError] Could not decode {path.name} as UTF-8: {e}")
    except OSError as e:
        print(f"  [OSError] Unexpected OS error for {path.name}: {e}")
    return None


def read_json_safely(path: Path) -> dict | None:
    try:
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"  [FileNotFoundError] JSON file not found: {path.name}")
    except json.JSONDecodeError as e:
        print(f"  [JSONDecodeError] Invalid JSON in {path.name} at line {e.lineno}, col {e.colno}: {e.msg}")
    except OSError as e:
        print(f"  [OSError] Failed reading {path.name}: {e}")
    return None


def write_text_safely(path: Path, content: str) -> bool:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as f:
            f.write(content)
        return True
    except (PermissionError, IsADirectoryError, OSError) as e:
        print(f"  [{type(e).__name__}] Could not write {path.name}: {e}")
        return False


if __name__ == "__main__":
    print("=== File Exception Handling Demo ===")
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)

        print("\n--- 1. Missing file ---")
        read_text_safely(tmp_dir / "missing.txt")

        print("\n--- 2. Path is a directory ---")
        read_text_safely(tmp_dir)

        print("\n--- 3. Valid write & read ---")
        good_file = tmp_dir / "notes.txt"
        if write_text_safely(good_file, "Hello, safe file handling!"):
            print(f"  Content: {read_text_safely(good_file)}")

        print("\n--- 4. UnicodeDecodeError ---")
        binary_file = tmp_dir / "bad_utf8.bin"
        binary_file.write_bytes(b"\xff\xfe\x00\x01")
        read_text_safely(binary_file)

        print("\n--- 5. JSONDecodeError ---")
        bad_json = tmp_dir / "broken.json"
        bad_json.write_text('{"name": "Alice", "age": }', encoding="utf-8")
        read_json_safely(bad_json)

        valid_json = tmp_dir / "user.json"
        valid_json.write_text('{"name": "Alice", "age": 30}', encoding="utf-8")
        print(f"  Parsed JSON: {read_json_safely(valid_json)}")

# Output:
# === File Exception Handling Demo ===
#
# --- 1. Missing file ---
#   [FileNotFoundError] File does not exist: missing.txt
#
# --- 2. Path is a directory ---
#   [PermissionError] Permission denied: tmpdy_rn5is
#
# --- 3. Valid write & read ---
#   Content: Hello, safe file handling!
#
# --- 4. UnicodeDecodeError ---
#   [UnicodeDecodeError] Could not decode bad_utf8.bin as UTF-8: 'utf-8' codec can't decode byte 0xff in position 0: invalid start byte
#
# --- 5. JSONDecodeError ---
#   [JSONDecodeError] Invalid JSON in broken.json at line 1, col 26: Expecting value
#   Parsed JSON: {'name': 'Alice', 'age': 30}
