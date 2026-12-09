from abc import ABC, abstractmethod

class Dish(ABC):
    @abstractmethod
    def serve(self):
        pass

class Dessert(ABC):
    @abstractmethod
    def serve(self):
        pass

class Sushi(Dish):
    def serve(self):
        print("Sushi")

class Pasta(Dish):
    def serve(self):
        print("Pasta")

class Mochi(Dessert):
    def serve(self):
        print("Mochi")

class Tiramisu(Dessert):
    def serve(self):
        print("Tiramisu")

class RestaurantFactory(ABC):
    @abstractmethod
    def create_dish(self):
        pass

    @abstractmethod
    def create_dessert(self):
        pass

class JapaneseFactory(RestaurantFactory):
    def create_dish(self):
        return Sushi()

    def create_dessert(self):
        return Mochi()

class ItalianFactory(RestaurantFactory):
    def create_dish(self):
        return Pasta()

    def create_dessert(self):
        return Tiramisu()

def serve_order(factory):
    dish = factory.create_dish()
    dessert = factory.create_dessert()
    dish.serve()
    dessert.serve()

serve_order(JapaneseFactory())
serve_order(ItalianFactory())
