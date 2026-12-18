#!/usr/bin/env python3
class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = height
        self._days_age = age

    def show(self) -> None:
        print(
            f"{self.name.capitalize()}: {self._height:.1f}cm, {self._days_age} days old"
        )

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days_age

    @staticmethod
    def more_year(year: int):
        more = False
        if year > 365:
            more = True
        print(f"Is {year} days more than a year? -> {more}")

    @classmethod
    def anonymous_plant(cls):
        return cls(
            name="Unknown plant",
            height=0,
            age=0,
        )


class Flower(Plant):
    def __init__(
        self, name: str, height: float, age: int, color: str, bloom: bool = False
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


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str,
        seeds: int,
        bloom: bool = False,
    ) -> None:
        super().__init__(name, height, age, color, bloom)
        self.seeds = seeds

    def bloom(self) -> None:
        super().bloom()
        self.seeds += 1

    def show(self):
        super().show()
        print(f" Seeds: {self.seeds}")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self):
        print(f"[asking the {self.name} to produce shade]")
        print(
            f"Tree {self.name.capitalize()} now produces a shade of {self._height:.1f}cm long and {self.trunk_diameter:.1f}cm wide."
        )


def main():
    print("=== Garden statistics ===")


if __name__ == "__main__":
    pass
