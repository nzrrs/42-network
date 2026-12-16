#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


def main() -> None:
    p1: Plant = Plant("Rose", 25, 30)
    p2: Plant = Plant("Sunflower", 80, 45)
    p3: Plant = Plant("Cactus", 15, 120)
    plants = [p1, p2, p3]

    print("=== Garden Plant Registry ===")
    for plant in plants:
        plant.show()


if __name__ == "__main__":
    main()
