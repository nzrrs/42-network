#!/usr/bin/env python3
class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name

        if height < 0:
            print(f"{name}: Error, height can't be negative. Setting it to 0.")
            self._height = 0.0
        else:
            self._height = height

        if age < 0:
            print(f"{name}: Error, age can't be negative. Setting it to 0.")
            self._days_age = 0
        else:
            self._days_age = age

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._days_age} days old")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days_age

    def set_height(self, height: float) -> int:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
            return 0
        else:
            self._height = height
            print(f"Height updated: {height}cm")
            return 1

    def set_age(self, age: int) -> int:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
            return 0
        else:
            self._days_age = age
            print(f"Age updated: {age} days")
            return 1


def main() -> None:
    print("=== Garden Security System ===")
    plant: Plant = Plant("Rose", 15, 10)
    print("Plant created: ", end="")
    plant.show()
    print()
    plant.set_height(25)
    plant.set_age(30)
    print()

    plant.set_height(-25)
    plant.set_age(-30)

    print()
    print("Current state: ", end="")
    plant.show()


if __name__ == "__main__":
    main()
