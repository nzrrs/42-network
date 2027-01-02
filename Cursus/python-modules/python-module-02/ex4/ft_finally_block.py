#!/usr/bin/env python3


class PlantError(Exception):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    if plant_name != plant_name.capitalize():
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")

    print(f"Watering {plant_name}: [OK]")


def test_watering_system() -> None:
    def water_test(plants: list[str]) -> None:
        try:
            print("Opening watering system")

            for plant in plants:
                water_plant(plant)

        except PlantError as error:
            print(f"Caught {error.__class__.__name__}: {error}")
            print(".. ending tests and returning to main")

        finally:
            print("Closing watering system")

    print("Testing valid plants...")
    water_test(["Tomato", "Lettuce", "Carrots"])

    print()
    print("Testing invalid plants...")
    water_test(["Tomato", "lettuce", "carrots"])


def main() -> None:
    print("=== Garden Watering System ===")
    print()
    test_watering_system()
    print()
    print("Cleanup always happens, even with errors!")


if __name__ == "__main__":
    main()
