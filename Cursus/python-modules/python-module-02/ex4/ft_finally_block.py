#!/usr/bin/env python3


class PlantError(Exception):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


def water_plant(plant_name: str) -> None:
    if plant_name != plant_name.capitalize():
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")

    print(f"Watering {plant_name}: [OK]")


def test_watering_system() -> None:
    valid_plants: list[str] = ["Tomato", "Lettuce", "Carrots"]
    invalid_plants: list[str] = ["Tomato", "lettuce", "carrots"]

    try:
        print("Testing valid plants...")
        print("Opening watering system")

        for plant in valid_plants:
            water_plant(plant)

        print("Closing watering system")
        print()
        print("Testing invalid plants...")
        print("Opening watering system")

        for plant in invalid_plants:
            water_plant(plant)

    except PlantError as error:
        print(f"Caught {error.__class__.__name__}: {error}")
        print(".. ending tests and returning to main")

    finally:
        print("Closing watering system")


def main() -> None:
    print("=== Garden Watering System ===")
    print()
    test_watering_system()
    print()
    print("Cleanup always happens, even with errors!")


if __name__ == "__main__":
    main()
