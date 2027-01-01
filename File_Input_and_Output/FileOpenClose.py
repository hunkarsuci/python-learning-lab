"""Demonstrate manual opening, reading, seeking and closing."""

from pathlib import Path

sample = Path(__file__).resolve().parents[1] / "test.txt"
my_file = open(sample, encoding="utf-8")
try:
    print(my_file.readline())  # Read the first line.
    my_file.seek(0)  # Return to the beginning.
    print(my_file.read())
    my_file.seek(0)
    print(my_file.readlines())
finally:
    my_file.close()  # Close even if reading fails.
