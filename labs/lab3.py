from abc import ABC, abstractmethod
# Singleton (одиночка)
class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def some_method(self):
        pass

a = Singleton()
b = Singleton()
print(a is b)

# Factory method (Фабричный метод)
class Logger(ABC):
    @abstractmethod
    def log(self, message):
        pass

class FileLogger(Logger):
    def log(self, message):
        print("Logging to file:", message)

class ConsoleLogger(Logger):
    def log(self, message):
        print("Logging to console:", message)

class LoggerFactory(ABC):
    @abstractmethod
    def create_logger(self):
        pass

    def log_message(self, message):
        logger = self.create_logger()
        logger.log(message)

class FileLoggerFactory(LoggerFactory):
    def create_logger(self):
        return FileLogger()

class ConsoleLoggerFactory(LoggerFactory):
    def create_logger(self):
        return ConsoleLogger()

factory1 = FileLoggerFactory()
factory2 = ConsoleLoggerFactory()

factory1.log_message("Hello")
factory2.log_message("Hello")

# Abstract factory (Абстрактная фабрика)
class Chair(ABC):
    @abstractmethod
    def use(self):
        pass

class ModernChair(Chair):
    def use(self):
        print("Modern chair")

class ClassicChair(Chair):
    def use(self):
        print("Classic chair")

class Table(ABC):
    @abstractmethod
    def use(self):
        pass

class ModernTable(Table):
    def use(self):
        print("Modern table")

class ClassicTable(Table):
    def use(self):
        print("Classic table")
class FurnitureFactory(ABC):
    @abstractmethod
    def create_chair(self):
        pass

    @abstractmethod
    def create_table(self):
        pass

class ModernFactory(FurnitureFactory):
    def create_chair(self):
        return ModernChair()

    def create_table(self):
        return ModernTable()


class ClassicFactory(FurnitureFactory):
    def create_chair(self):
        return ClassicChair()

    def create_table(self):
        return ClassicTable()

class Application:
    def __init__(self, factory):
        self.chair = factory.create_chair()
        self.table = factory.create_table()

    def use(self):
        self.chair.use()
        self.table.use()

app1 = Application(ModernFactory())
app1.use()

app2 = Application(ClassicFactory())
app2.use()

# Builder (Строитель)
class Pizza:
    def __init__(self):
        self.dough = None
        self.sauce = None
        self.topping = None


class PizzaBuilder(ABC):
    @abstractmethod
    def build_dough(self):
        pass

    @abstractmethod
    def build_sauce(self):
        pass

    @abstractmethod
    def build_topping(self):
        pass

    @abstractmethod
    def get_result(self):
        pass


class HawaiianBuilder(PizzaBuilder):
    def __init__(self):
        self.pizza = Pizza()

    def build_dough(self):
        self.pizza.dough = "Thin dough"

    def build_sauce(self):
        self.pizza.sauce = "Tomato sauce"

    def build_topping(self):
        self.pizza.topping = "Ham and pineapple"

    def get_result(self):
        return self.pizza


class Director:
    def construct(self, builder):
        builder.build_dough()
        builder.build_sauce()
        builder.build_topping()


builder = HawaiianBuilder()
director = Director()

director.construct(builder)
pizza = builder.get_result()

print(pizza.dough, pizza.sauce, pizza.topping)
