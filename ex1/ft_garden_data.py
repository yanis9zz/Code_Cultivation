class Plant:
    name: str
    height: int
    age: int

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")

    rose = Plant()
    rose.name = "Rose"
    rose.height = 25
    rose.age = 30
    rose.show()

    magnolia = Plant()
    magnolia.name = "Magnolia"
    magnolia.height = 2
    magnolia.age = 3
    magnolia.show()

    sunflower = Plant()
    sunflower.name = "Sunflower"
    sunflower.height = 19
    sunflower.age = 18
    sunflower.show()
