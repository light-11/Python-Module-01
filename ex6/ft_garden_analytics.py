class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            self._height = 0.0
        else:
            self._height = height
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            self._age = 0
        else:
            self._age = age
        self._stats = self.Inner_class()

    class Inner_class:
        def __init__(self) -> None:
            self._grow = 0
            self._age = 0
            self._show = 0

        def print_stats(self) -> None:
            print(f"Stats: {self._grow} grow, {self._age} age,"
                  f"{self._show} show")

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")
        self._stats._show += 1

    def grow(self) -> None:
        self._height = self._height + 0.8
        self._height = round(self._height, 1)
        self._stats._grow += 1

    def age(self) -> None:
        self._age = self._age + 1
        self._stats._age += 1

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {height}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {age} days")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    @staticmethod
    def chack_year_old(year_old: int) -> None:
        if year_old > 365:
            print(f"Is {year_old} days more than a year? -> True")
        else:
            print(f"Is {year_old} days more than a year? -> False")

    @classmethod
    def unknown_plant(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.bloom_bool = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.bloom_bool:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")

    def bloom(self) -> None:
        self.bloom_bool = True


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self.seed = 0

    def bloom(self) -> None:
        super().bloom()
        self.seed = 42

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seed}")


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 age: int, trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._stats: Tree.TreeStats = self.TreeStats()
        self.trunk_diameter = trunk_diameter
        self.produce_shade_bool = False

    class TreeStats(Plant.Inner_class):
        def __init__(self) -> None:
            super().__init__()
            self._shade = 0

        def print_stats(self) -> None:
            super().print_stats()
            print(f" {self._shade} shade")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")
        if self.produce_shade_bool:
            print(f"Tree {self.name} now produces a shade of "
                  f"{self._height}cm long and {self.trunk_diameter}cm wide.")

    def produce_shade(self) -> None:
        self.produce_shade_bool = True
        self._stats._shade = self._stats._shade + 1


class Vegetable(Plant):
    def __init__(self, name: str, height: float,
                 age: int, harvest_season: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = 0
        self.grown_today = False

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")

    def grow(self) -> None:
        super().grow()
        self.grown_today = True

    def age(self) -> None:
        super().age()
        if self.grown_today:
            self.nutritional_value = self.nutritional_value + 1
        self.grown_today = False


def stats(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant._stats.print_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    Plant.chack_year_old(30)
    Plant.chack_year_old(400)
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    stats(rose)
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    oak.show()
    stats(oak)
    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    stats(sunflower)
    print("=== Anonymous")
    unknown = Plant.unknown_plant()
    unknown.show()
    stats(unknown)
