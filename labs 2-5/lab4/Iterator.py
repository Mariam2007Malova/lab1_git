# Iterator
class PageIterator:
    def __init__(self, pages):
        self.__pages = tuple(pages)
        self.__index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.__index >= len(self.__pages):
            raise StopIteration

        page = self.__pages[self.__index]
        self.__index += 1
        return page


class Book:
    def __init__(self, pages):
        self.__pages = tuple(pages)

    def __iter__(self):
        return PageIterator(self.__pages)


book = Book(["Page 1", "Page 2", "Page 3"])

first = iter(book)
second = iter(book)

print(next(first))
print(next(first))
print(next(second))
