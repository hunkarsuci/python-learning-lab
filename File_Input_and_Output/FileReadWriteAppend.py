"""Read a local text file using a context manager."""

from pathlib import Path

sample = Path(__file__).with_name("sad.txt")

try:
    with sample.open(encoding="utf-8") as my_file:
        print(my_file.read())
except FileNotFoundError:
    print(f"File not found: {sample}")
    raise
except OSError:
    print(f"Unable to read: {sample}")
    raise
