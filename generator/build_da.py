"""Build the Danish edition of the book (the same as: build_lang.py da).

Run:  ./venv/bin/python build_da.py [output.pdf]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import build, main as _main  # noqa: E402


def main():
    return _main("da")


if __name__ == "__main__":
    build("da", sys.argv[1] if len(sys.argv) > 1 else None)
