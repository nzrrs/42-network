#!/usr/bin/env python3


class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

        def display(self) -> None:
            print(
                f"Stats: {self._grow_count} grow, {self._age_count} age",
                end="",
            )
            print(f", {self._show_count} show")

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
        self._stats = self.Stats()

    def show(self) -> None:
        self._stats._show_count += 1
        print(f"{self.name.capitalize()}: {self._height:.1f}cm", end="")
        print(f", {self._days_age} days old")

    def grow(self) -> None:
        self._stats._grow_count += 1
        self._height = round(self._height + 8, 1)

    def age(self) -> None:
        self._stats._age_count += 1
        self._days_age += 1

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days_age

    @staticmethod
    def is_year_old(year: int) -> None:
        more = False
        if year > 365:
            more = True
        print(f"Is {year} days more than a year? -> {more}")

    @classmethod
    def anonymous_plant(cls) -> "Plant":
        return cls(
            name="Unknown plant",
            height=0,
            age=0,
        )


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
        print(f"[asking the {self.name} to grow and bloom]")
        self.grow()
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
        print(f"[make {self.name} grow, age and bloom]")
        self.grow()
        self.age()
        self.blooming = True
        self.seeds += 42

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seeds}")

    def grow(self) -> None:
        self._stats._grow_count += 1
        self._height = round(self._height + 30, 1)

    def age(self) -> None:
        self._stats._age_count += 1
        self._days_age += 20


class Tree(Plant):
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_count = 0

        def display(self) -> None:
            super().display()
            print(f" {self._shade_count} shade")

    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._stats: Tree.Stats = self.Stats()
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        self._stats._shade_count += 1
        print(f"[asking the {self.name} to produce shade]")
        print(f"Tree {self.name.capitalize()} now produces a shade of", end="")
        print(f" {self._height:.1f}cm long and", end="")
        print(f" {self.trunk_diameter:.1f}cm wide.")


def print_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.name.capitalize()}]")
    plant._stats.display()


def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    Plant.is_year_old(30)
    Plant.is_year_old(400)

    print()

    print("=== Flower")
    flower: Flower = Flower("rose", 15, 10, "red")
    flower.show()
    print_stats(flower)
    flower.bloom()
    flower.show()
    print_stats(flower)

    print()

    print("=== Tree")
    tree: Tree = Tree("oak", 200, 365, 5)
    tree.show()
    print_stats(tree)
    tree.produce_shade()
    print_stats(tree)

    print()

    print("=== Seed")
    seed: Seed = Seed("sunflower", 80, 45, "yellow", 0)
    seed.show()
    seed.bloom()
    seed.show()
    print_stats(seed)

    print()

    print("=== Anonymous")
    anonymous: Plant = Plant.anonymous_plant()
    anonymous.show()
    print_stats(anonymous)


if __name__ == "__main__":
    main()
