class Warehouse:
    def __init__(self, name, products, following=None):
        self.__name = name
        self.__products = products
        self.__next = following

    def handle(self, product):
        if product in self.__products:
            return self.__name
        if self.__next is not None:
            return self.__next.handle(product)
        return "Товар не найден"


warehouse3 = Warehouse("Склад 3", ["TV"])
warehouse2 = Warehouse("Склад 2", ["Laptop"], warehouse3)
warehouse1 = Warehouse("Склад 1", ["Phone"], warehouse2)

print(warehouse1.handle("Phone"))
print(warehouse1.handle("Laptop"))
print(warehouse1.handle("TV"))
print(warehouse1.handle("Tablet"))