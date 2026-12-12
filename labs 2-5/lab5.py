from abc import ABC, abstractmethod


# Proxy (Заместитель)

class Account(ABC):
    @abstractmethod
    def get_balance(self):
        pass


class BankAccount(Account):
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance


class AccountProxy(Account):
    def __init__(self, account: Account, has_access):
        self.__account = account
        self.__has_access = has_access

    def get_balance(self):
        if not self.__has_access:
            raise PermissionError("Access denied")
        return self.__account.get_balance()


account = BankAccount(5000)

proxy = AccountProxy(account, True)
print(proxy.get_balance())

proxy = AccountProxy(account, False)

try:
    print(proxy.get_balance())
except PermissionError as error:
    print(error)


# Bridge (Мост)

class Renderer(ABC):
    @abstractmethod
    def render(self, shape):
        pass


class VectorRenderer(Renderer):
    def render(self, shape):
        print("Vector drawing:", shape)


class RasterRenderer(Renderer):
    def render(self, shape):
        print("Raster drawing:", shape)


class Shape(ABC):
    def __init__(self, renderer: Renderer):
        self._renderer = renderer

    @abstractmethod
    def draw(self):
        pass


class Circle(Shape):
    def draw(self):
        self._renderer.render("Circle")


class Square(Shape):
    def draw(self):
        self._renderer.render("Square")


Circle(VectorRenderer()).draw()
Circle(RasterRenderer()).draw()

Square(VectorRenderer()).draw()
Square(RasterRenderer()).draw()


# Adapter (Адаптер)

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class ExternalPayment:
    def make_payment(self, cents):
        print("Payment in cents:", cents)


class PaymentAdapter(Payment):
    def __init__(self, payment: ExternalPayment):
        self.__payment = payment

    def pay(self, amount):
        self.__payment.make_payment(amount * 100)


def checkout(payment: Payment, amount):
    payment.pay(amount)


payment = ExternalPayment()
adapter = PaymentAdapter(payment)

checkout(adapter, 50)
