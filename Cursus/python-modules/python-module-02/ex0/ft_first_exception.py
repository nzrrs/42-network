#!/usr/bin/env python3
def input_temperature(temp_str: str) -> int:
    temperature: int = int(temp_str)
    return temperature


def test_temperature(temp_str: str) -> None:
    try:
        print(f"Input data is '{temp_str}'")
        res = input_temperature(temp_str)
        print(f"Temperature now is {res}°C")
    except ValueError as error:
        print("Caught input_temperature error:", error)


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()
    test_temperature("25")
    print()
    test_temperature("abc")
    print()
    print("All tests completed - program didn't crash!")
