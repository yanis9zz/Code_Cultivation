class Plant:
    name: str
    height: float
    days: int
    growth: float

    def __init__(self, name: str, height: float,
                 days: int, growth: float = 1.0) -> None:
        self.name = name
        self.height = height
        self.days = days
        self.growth = growth

    def grow(self) -> None:
        self.height = round(self.height + self.growth, 2)

    def age(self) -> None:
        self.days += 1

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.days} days old")


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    plants = [Plant("Rose", 25.0, 30, 0.8),
              Plant("Magnolia", 23.2, 2),
              Plant("Sunflower", 2.2, 1, 0.2),
              Plant("Cosmos", 17.4, 18),
              Plant("Edelweiss", 19.0, 29, 0.9)]
    for plant in plants:
        print("Created:", end=" ")
        plant.show()
