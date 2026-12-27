#!/usr/bin/env python3


class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:

        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def test_custom_errors() -> None:

    try:
        print("Testing PlantError...")
        raise PlantError("The tomato plant is wilting!")
    except PlantError as error:
        print(f"Caught {error.__class__.__name__}: {error}")
        print()

    try:
        print("Testing WaterError...")
        raise WaterError("Not enough water in the tank!")
    except WaterError as error:
        print(f"Caught {error.__class__.__name__}: {error}")
        print()

    try:
        print("Testing catching all garden errors...")
        raise GardenError("The tomato plant is wilting!")
    except GardenError as error:
        print(f"Caught {error.__class__.__name__}: {error}")

    try:
        raise GardenError("Not enough water in the tank!")
    except GardenError as error:
        print(f"Caught {error.__class__.__name__}: {error}")
        print()


def main() -> None:
    print("=== Custom Garden Errors Demo ===")
    print()
    test_custom_errors()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    main()
