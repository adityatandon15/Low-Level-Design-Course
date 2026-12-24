from abc import ABC, abstractmethod


# Interface for document elements
class DocumentElement(ABC):

    @abstractmethod
    def render(self) -> str:
        pass


# Concrete implementation for text elements
class TextElement(DocumentElement):

    def __init__(self, text: str):
        self.__text = text

    def render(self) -> str:
        return self.__text


# Concrete implementation for image elements
class ImageElement(DocumentElement):

    def __init__(self, image_path: str):
        self.__image_path = image_path

    def render(self) -> str:
        return f"[Image: {self.__image_path}]"


# NewLineElement represents a line break in the document.
class NewLineElement(DocumentElement):

    def render(self) -> str:
        return "\n"


# TabSpaceElement represents a tab space in the document.
class TabSpaceElement(DocumentElement):

    def render(self) -> str:
        return "\t"


# Document class responsible for holding a collection of elements
class Document:

    def __init__(self):
        self.__document_elements: list[DocumentElement] = []

    def add_element(self, element: DocumentElement) -> None:
        self.__document_elements.append(element)

    # Renders the document by concatenating the render output of all elements.
    def render(self) -> str:
        result = ""
        for element in self.__document_elements:
            result += element.render()
        return result


# Persistence Interface
class Persistence(ABC):

    @abstractmethod
    def save(self, data: str) -> None:
        pass


# FileStorage implementation of Persistence
class FileStorage(Persistence):

    def save(self, data: str) -> None:
        try:
            with open("document.txt", "w") as out_file:
                out_file.write(data)
            print("Document saved to document.txt")
        except OSError:
            print("Error: Unable to open file for writing.")


# Placeholder DBStorage implementation
class DBStorage(Persistence):

    def save(self, data: str) -> None:
        # Save to DB
        pass


# DocumentEditor class managing client interactions
class DocumentEditor:

    def __init__(self, document: Document, storage: Persistence):
        self.__document = document
        self.__storage = storage
        self.__rendered_document = ""

    def add_text(self, text: str) -> None:
        self.__document.add_element(TextElement(text))

    def add_image(self, image_path: str) -> None:
        self.__document.add_element(ImageElement(image_path))

    # Adds a new line to the document.
    def add_new_line(self) -> None:
        self.__document.add_element(NewLineElement())

    # Adds a tab space to the document.
    def add_tab_space(self) -> None:
        self.__document.add_element(TabSpaceElement())

    def render_document(self) -> str:
        if not self.__rendered_document:
            self.__rendered_document = self.__document.render()
        return self.__rendered_document

    def save_document(self) -> None:
        self.__storage.save(self.render_document())


# Client usage example
def main():
    document = Document()
    persistence: Persistence = FileStorage()

    editor = DocumentEditor(document, persistence)

    # Simulate a client using the editor with common text formatting features.
    editor.add_text("Hello, world!")
    editor.add_new_line()
    editor.add_text("This is a real-world document editor example.")
    editor.add_new_line()
    editor.add_tab_space()
    editor.add_text("Indented text after a tab space.")
    editor.add_new_line()
    editor.add_image("picture.jpg")

    # Render and display the final document.
    print(editor.render_document())

    editor.save_document()


if __name__ == "__main__":
    main()
