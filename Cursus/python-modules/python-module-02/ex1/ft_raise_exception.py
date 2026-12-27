#!/usr/bin/env python3
def input_temperature(temp_str: str) -> int:
    temperature: int = int(temp_str)
    if temperature < 0:
        raise ValueError(f"{temperature}°C is too cold for plants (min 0°C)")
    elif temperature > 40:
        raise ValueError(f"{temperature}°C is too hot for plants (max 40°C)")

    return temperature


def test_temperature() -> None:
    inputs: list[str] = ["25", "abc", "100", "-50"]
    for input in inputs:
        try:
            print(f"Input data is '{input}'")
            res = input_temperature(input)
            print(f"Temperature is now {res}°C")
            print()
        except ValueError as error:
            print("Caught input_temperature error:", error)
            print()


def main() -> None:
    print("=== Garden Temperature Checker ===")
    print()
    test_temperature()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    main()
