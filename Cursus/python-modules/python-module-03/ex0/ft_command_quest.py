#!/usr/bin/env python3
import sys


def main() -> None:
    print("=== Command Quest ===")
    total_args: int = len(sys.argv)
    if total_args == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {total_args - 1}")
        i: int = 1
        while i < total_args:
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1
    print(f"Total arguments: {total_args}")


if __name__ == "__main__":
    main()
