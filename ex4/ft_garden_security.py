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


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print("Plant created:", end=" ")
    rose.show()
    rose.set_height(25.0)
    rose.set_age(30)
    rose.set_height(-23.4)
    rose.set_age(-345)
    print("Current state:", end=" ")
    rose.show()
