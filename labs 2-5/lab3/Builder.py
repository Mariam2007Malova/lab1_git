class House:
    def __init__(self, foundation, walls, roof, parts):
        if not foundation or not walls or not roof:
            raise ValueError("House is incomplete")

        self.__foundation = foundation
        self.__walls = walls
        self.__roof = roof
        self.__parts = tuple(parts)

    def __str__(self):
        return (f"Foundation: {self.__foundation}\n"
                f"Walls: {self.__walls}\n"
                f"Roof: {self.__roof}\n"
                f"Parts: {self.__parts}")


class HouseBuilder:
    def __init__(self):
        self.__foundation = None
        self.__walls = None
        self.__roof = None
        self.__parts = []

    def build_foundation(self, material):
        self.__foundation = material
        return self

    def build_walls(self, material):
        self.__walls = material
        return self

    def build_roof(self, material):
        self.__roof = material
        return self

    def add(self, part):
        self.__parts.append(part)
        return self

    def build(self):
        return House(self.__foundation, self.__walls,
                     self.__roof, self.__parts)


def make_brick_house(builder):
    return (builder
            .build_foundation("Concrete")
            .build_walls("Brick")
            .build_roof("Metal")
            .add("Windows")
            .add("Doors")
            .add("Garage")
            .build())


def make_wooden_house(builder):
    return (builder
            .build_foundation("Stone")
            .build_walls("Wood")
            .build_roof("Tiles")
            .add("Windows")
            .add("Doors")
            .add("Terrace")
            .build())


house1 = make_brick_house(HouseBuilder())
house2 = make_wooden_house(HouseBuilder())

print(house1)
print()
print(house2)
