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
        print(f"{self.name.capitalize()}: {self._height:.1f}cm, ", end="")
        print(f"{self._days_age} days old")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days_age


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str,
        bloom: bool = False,
    ) -> None:
        super().__init__(name, height, age)
        self.blooming = bloom
        self.color = color

    def bloom(self) -> None:
        print(f"[asking the {self.name} to bloom]")
        self.blooming = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.blooming:
            print(f" {self.name.capitalize()} is blooming beautifully!")
        else:
            print(f" {self.name.capitalize()} has not bloomed yet")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(f"[asking the {self.name} to produce shade]")
        print(f"Tree {self.name.capitalize()} now produces a shade of", end="")
        print(f" {self._height:.1f}cm long and", end="")
        print(f" {self.trunk_diameter:.1f}cm wide.")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str,
        nutritional_value: int,
    ) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")

    def grow_and_age(self) -> None:
        print(f"[make {self.name} grow and age for 20 days]")
        self._days_age += 20
        self._height += 20 * 2.1
        self.nutritional_value += 20


def main() -> None:
    print("=== Garden Plant Types ===")

    print("=== Flower")
    rose = Flower("rose", 15.0, 10, "red")
    rose.show()
    rose.bloom()
    rose.show()

    print()

    print("=== Tree")
    oak = Tree("oak", 200.0, 365, 5.0)
    oak.show()
    oak.produce_shade()

    print()

    print("=== Vegetable")
    tomato = Vegetable("tomato", 5.0, 10, "April", 0)
    tomato.show()
    tomato.grow_and_age()
    tomato.show()


if __name__ == "__main__":
    main()
