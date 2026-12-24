class DocumentEditor:

    def __init__(self):
        self.__document_elements: list[str] = []
        self.__rendered_document = ""

    # Adds text as a plain string
    def add_text(self, text: str) -> None:
        self.__document_elements.append(text)

    # Adds an image represented by its file path
    def add_image(self, image_path: str) -> None:
        self.__document_elements.append(image_path)

    # Renders the document by checking the type of each element at runtime
    def render_document(self) -> str:
        if not self.__rendered_document:
            result = ""
            for element in self.__document_elements:
                if len(element) > 4 and (element.endswith(".jpg") or element.endswith(".png")):
                    result += f"[Image: {element}]\n"
                else:
                    result += element + "\n"
            self.__rendered_document = result
        return self.__rendered_document

    def save_to_file(self) -> None:
        try:
            with open("document.txt", "w") as file:
                file.write(self.render_document())
            print("Document saved to document.txt")
        except OSError:
            print("Error: Unable to open file for writing.")


# Main Execution
def main():
    editor = DocumentEditor()
    editor.add_text("Hello, world!")
    editor.add_image("picture.jpg")
    editor.add_text("This is a document editor.")

    print(editor.render_document())

    editor.save_to_file()


if __name__ == "__main__":
    main()
