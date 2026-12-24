from abc import ABC, abstractmethod


# Base interface for files and folders
class FileSystemItem(ABC):

    @abstractmethod
    def ls(self, indent: int) -> None:
        pass

    @abstractmethod
    def open_all(self, indent: int) -> None:
        pass

    @abstractmethod
    def get_size(self) -> int:
        pass

    @abstractmethod
    def cd(self, name: str) -> "FileSystemItem | None":
        pass

    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def is_folder(self) -> bool:
        pass


# Leaf: File
class File(FileSystemItem):

    def __init__(self, n: str, s: int):
        self.__name = n
        self.__size = s

    def ls(self, indent: int) -> None:
        indent_spaces = " " * indent
        print(indent_spaces + self.__name)

    def open_all(self, indent: int) -> None:
        indent_spaces = " " * indent
        print(indent_spaces + self.__name)

    def get_size(self) -> int:
        return self.__size

    def cd(self, name: str) -> FileSystemItem | None:
        return None

    def get_name(self) -> str:
        return self.__name

    def is_folder(self) -> bool:
        return False


# Composite: Folder
class Folder(FileSystemItem):

    def __init__(self, n: str):
        self.__name = n
        self.__children: list[FileSystemItem] = []

    def add(self, item: FileSystemItem) -> None:
        self.__children.append(item)

    def ls(self, indent: int) -> None:
        indent_spaces = " " * indent
        for child in self.__children:
            if child.is_folder():
                print(f"{indent_spaces}+ {child.get_name()}")
            else:
                print(f"{indent_spaces}{child.get_name()}")

    def open_all(self, indent: int) -> None:
        indent_spaces = " " * indent
        print(f"{indent_spaces}+ {self.__name}")
        for child in self.__children:
            child.open_all(indent + 4)

    def get_size(self) -> int:
        total = 0
        for child in self.__children:
            total += child.get_size()
        return total

    def cd(self, target: str) -> FileSystemItem | None:
        for child in self.__children:
            if child.is_folder() and child.get_name() == target:
                return child
        # not found or not a folder
        return None

    def get_name(self) -> str:
        return self.__name

    def is_folder(self) -> bool:
        return True


# Main Execution
def main():
    # Build file system
    root = Folder("root")
    root.add(File("file1.txt", 1))
    root.add(File("file2.txt", 1))

    docs = Folder("docs")
    docs.add(File("resume.pdf", 1))
    docs.add(File("notes.txt", 1))
    root.add(docs)

    images = Folder("images")
    images.add(File("photo.jpg", 1))
    root.add(images)

    root.ls(0)

    docs.ls(0)

    root.open_all(0)

    cwd = root.cd("docs")
    if cwd is not None:
        cwd.ls(0)
    else:
        print("\nCould not cd into docs\n")

    print(root.get_size())


if __name__ == "__main__":
    main()
