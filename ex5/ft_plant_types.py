class Plant:
    name: str
    _height: float
    _days: int
    growth: float

    def __init__(self, name: str, height: float,
                 days: int, growth: float = 1.0) -> None:
        self.name = name
        if height < 0:
            height = 0.0
            print(f"{self.name}: Error, height can't be negative")
        if days < 0:
            days = 0
            print(f"{self.name}: Error, age can't be negative")
        self._height = height
        self._days = days
        self.growth = growth

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {self._height}cm")

    def get_age(self) -> int:
        return self._days

    def set_age(self, days: int) -> None:
        if days < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._days = days
            print(f"Age updated: {self._days} days")

    def grow(self) -> None:
        self._height = round(self._height + self.growth, 2)

    def age(self) -> None:
        self._days += 1

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._days} days old")


class Flower(Plant):
    has_bloomed: bool
    color: str

    def __init__(self, name: str, height: float, days: int,
                 color: str, growth: float = 1.0) -> None:
        super().__init__(name, height, days, growth)
        self.color = color
        self.has_bloomed = False

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if self.has_bloomed:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")

    def bloom(self) -> None:
        if self.has_bloomed:
            return
        else:
            self.has_bloomed = True


class Tree(Plant):
    trunk_diameter: float

    def __init__(self, name: str, height: float, days: int,
                 trunk_diameter: float, growth: float = 1.0) -> None:
        super().__init__(name, height, days, growth)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self._height}cm long and {self.trunk_diameter}cm wide.")


class Vegetable(Plant):
    harvest_season: str
    nutritional_value: float

    def __init__(self, name: str, height: float, days: int,
                 harvest_season: str,
                 nutritional_value: float, growth: float = 1.0) -> None:
        super().__init__(name, height, days, growth)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value:g}")

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 0.5

    def age(self) -> None:
        super().age()
        self.nutritional_value += 0.5


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    print("=== Flower ===")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("\n=== Tree ===")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("\n=== Vegetable ===")
    tomato = Vegetable("Tomato", 5.0, 10, "April", 0, 2.1)
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for i in range(0, 20):
        tomato.grow()
        tomato.age()
    tomato.show()
