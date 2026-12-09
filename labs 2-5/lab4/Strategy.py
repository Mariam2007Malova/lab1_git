class RegularDiscount:
    def calculate(self, price):
        return price * 0.9


class HolidayDiscount:
    def calculate(self, price):
        return price * 0.8


class Shop:
    def __init__(self, strategy):
        self.__strategy = strategy

    def set_strategy(self, strategy):
        self.__strategy = strategy

    def calculate(self, price):
        return self.__strategy.calculate(price)


shop = Shop(RegularDiscount())
print(shop.calculate(1000))

shop.set_strategy(HolidayDiscount())
print(shop.calculate(1000))
