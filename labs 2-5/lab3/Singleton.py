class GameScore:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.score = 0
        return cls._instance

    def add_score(self, points):
        self.score += points


a = GameScore()
b = GameScore()

a.add_score(100)
b.add_score(50)

print(a is b)
print(a.score)
print(b.score)
