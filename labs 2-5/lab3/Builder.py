class House:
    def __init__(self, foundation, walls, parts):
        self.foundation = foundation
        self.walls = walls
        self.parts = parts


class HouseBuilder:
    def __init__(self, foundation, walls):
        self.foundation = foundation
        self.walls = walls
        self.parts = []

    def add(self, part):
        self.parts.append(part)
        return self

    def build(self):
        return House(self.foundation, self.walls,
                     tuple(self.parts))


def make_house(builder):
    return (builder
            .add("Roof")
            .add("Windows")
            .add("Doors")
            .build())


house = make_house(HouseBuilder("Concrete", "Brick"))

print(house.foundation)
print(house.walls)
print(house.parts)
