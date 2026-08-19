class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age_days = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age_days} days old")

    def grow(self) -> None:
        self.height = self.height + 0.8
        self.height = round(self.height, 1)

    def age(self) -> None:
        self.age_days = self.age_days + 1


if __name__ == "__main__":
    rose = Plant("Rose", 25.0, 30)
    first_height = rose.height
    rose.show()
    print("=== Garden Plant Growth ===")
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()
    print(f"Growth this week: {round(rose.height - first_height, 1)}cm")
