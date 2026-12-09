from abc import ABC, abstractmethod


class Document(ABC):
    @abstractmethod
    def save(self, text):
        pass


class PDFDocument(Document):
    def save(self, text):
        print("Saving PDF:", text)


class WordDocument(Document):
    def save(self, text):
        print("Saving Word:", text)


class DocumentCreator(ABC):
    @abstractmethod
    def create_document(self) -> Document:
        pass

    def save_document(self, text):
        document = self.create_document()
        document.save(text)


class PDFCreator(DocumentCreator):
    def create_document(self):
        return PDFDocument()


class WordCreator(DocumentCreator):
    def create_document(self):
        return WordDocument()


creator = PDFCreator()
creator.save_document("Laboratory work")

creator = WordCreator()
creator.save_document("Laboratory work")
