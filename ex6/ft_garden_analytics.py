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
        self._stats = Plant.Statistics()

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
        self._stats.record_grow()

    def age(self, days: int = 1) -> None:
        self._days += days
        self._stats.record_age()

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._days} days old")
        self._stats.record_show()

    @staticmethod
    def is_older_than_year(days: int) -> bool:
        return days > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    class Statistics:
        _grow_index: int
        _age_index: int
        _show_index: int

        def __init__(self) -> None:
            self._grow_index = 0
            self._age_index = 0
            self._show_index = 0

        def record_grow(self) -> None:
            self._grow_index += 1

        def record_age(self) -> None:
            self._age_index += 1

        def record_show(self) -> None:
            self._show_index += 1

        def display(self) -> None:
            print(
                f"Stats: {self._grow_index} grow, "
                f"{self._age_index} age, {self._show_index} show"
            )

    def display_extra_statistics(self) -> None:
        pass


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
    _shade_calls: int

    def __init__(self, name: str, height: float, days: int,
                 trunk_diameter: float, growth: float = 1.0) -> None:
        super().__init__(name, height, days, growth)
        self.trunk_diameter = trunk_diameter
        self._shade_calls = 0

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self._height}cm long and {self.trunk_diameter}cm wide.")
        self._shade_calls += 1

    def display_extra_statistics(self) -> None:
        print(f"{self._shade_calls} shade")


class Vegetable(Plant):
    harvest_season: str
    nutritional_value: float

    def __init__(self, name: str, height: float, days: int,
                 harvest_season: str, growth: float = 1.0) -> None:
        super().__init__(name, height, days, growth)
        self.harvest_season = harvest_season
        self.nutritional_value = 0.0

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value:g}")

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 0.5

    def age(self, days: int = 1) -> None:
        super().age(days)
        self.nutritional_value += 0.5 * days


class Seed(Flower):
    expected_seeds: int
    seeds: int

    def __init__(self, name: str, height: float, days: int,
                 color: str, expected_seeds: int, growth: float = 1.0) -> None:
        super().__init__(name, height, days, color, growth)
        self.expected_seeds = expected_seeds
        self.seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self.seeds = self.expected_seeds

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seeds}")


def display_plant_statistics(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant._stats.display()
    plant.display_extra_statistics()


if __name__ == "__main__":
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> "
          f"{Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> "
          f"{Plant.is_older_than_year(400)}")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red", 8.0)
    rose.show()
    display_plant_statistics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    display_plant_statistics(rose)

    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_plant_statistics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_plant_statistics(oak)

    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow", 42, 30.0)
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    display_plant_statistics(sunflower)

    print("\n=== Anonymous")
    anonymous = Plant.create_anonymous()
    anonymous.show()
    display_plant_statistics(anonymous)
