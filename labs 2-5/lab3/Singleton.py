class GameScore:
    __instance = None

    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
            cls.__instance.__score = 0
        return cls.__instance

    def add_score(self, points):
        if points < 0:
            raise ValueError("Points cannot be negative")
        self.__score += points

    def get_score(self):
        return self.__score


a = GameScore()
b = GameScore()

a.add_score(100)
b.add_score(50)

print(a is b)
print(a.get_score())
print(b.get_score())
