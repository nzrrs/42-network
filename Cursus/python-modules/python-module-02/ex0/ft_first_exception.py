#!/usr/bin/env python3
def input_temperature(temp_str: str) -> int:
    temperature: int = int(temp_str)
    return temperature


def test_temperature() -> None:
    inputs: list[str] = ["25", "abc"]
    for input in inputs:
        try:
            print(f"Input data is '{input}'")
            res = input_temperature(input)
            print(f"Temperature is now {res}°C")
            print()
        except ValueError as error:
            print("Caught input_temperature error:", error)
            print()


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()
    test_temperature()
    print("All tests completed - program didn't crash!")
