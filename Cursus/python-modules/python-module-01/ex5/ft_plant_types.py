#!/usr/bin/env python
class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height = height
        self._days_age = age

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._days_age} days old")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days_age


class Flower(Plant):
    pass


class Tree(Plant):
    pass


class Vegetable(Plant):
    pass
