#!/usr/bin/env python3
class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = round(height, 1)
        self.days_age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.days_age} days old")

    def age(self) -> None:
        self.days_age += 1

    def grow(self) -> None:
        self.height = round(self.height + 0.8, 1)


def main() -> None:

    print("=== Garden Plant Growth ===")
    plant1: Plant = Plant("Rose", 25.0, 30)
    for i in range(0, 8, 1):
        if i != 0:
            print(f"=== Day {i} ===")
            plant1.age()
            plant1.grow()
            plant1.show()
        else:
            plant1.show()

    print(f"Growth this week: {round(0.8 * 7, 1)}cm ")


if __name__ == "__main__":
    main()
