from abc import ABC, abstractmethod


class FileSystemItem(ABC):

    def __init__(self, item_name: str):
        self._name = item_name

    @property
    def name(self) -> str:
        return self._name

    @abstractmethod
    def accept(self, visitor: "FileSystemVisitor") -> None:
        pass


class TextFile(FileSystemItem):

    def __init__(self, file_name: str, file_content: str):
        super().__init__(file_name)
        self.__content = file_content

    @property
    def content(self) -> str:
        return self.__content

    def accept(self, visitor: "FileSystemVisitor") -> None:
        visitor.visit_text_file(self)


class ImageFile(FileSystemItem):

    def __init__(self, file_name: str):
        super().__init__(file_name)

    def accept(self, visitor: "FileSystemVisitor") -> None:
        visitor.visit_image_file(self)


class VideoFile(FileSystemItem):

    def __init__(self, file_name: str):
        super().__init__(file_name)

    def accept(self, visitor: "FileSystemVisitor") -> None:
        visitor.visit_video_file(self)


# Visitor Interface
# Java and C++ overload visit() for each file type. Python has no method
# overloading, so each file type gets its own visit method instead.
class FileSystemVisitor(ABC):

    @abstractmethod
    def visit_text_file(self, file: TextFile) -> None:
        pass

    @abstractmethod
    def visit_image_file(self, file: ImageFile) -> None:
        pass

    @abstractmethod
    def visit_video_file(self, file: VideoFile) -> None:
        pass


# 1. Size calculation visitor
class SizeCalculationVisitor(FileSystemVisitor):

    def visit_text_file(self, file: TextFile) -> None:
        print(f"Calculating size for TEXT file: {file.name}")

    def visit_image_file(self, file: ImageFile) -> None:
        print(f"Calculating size for IMAGE file: {file.name}")

    def visit_video_file(self, file: VideoFile) -> None:
        print(f"Calculating size for VIDEO file: {file.name}")


# 2. Compression Visitor
class CompressionVisitor(FileSystemVisitor):

    def visit_text_file(self, file: TextFile) -> None:
        print(f"Compressing TEXT file: {file.name}")

    def visit_image_file(self, file: ImageFile) -> None:
        print(f"Compressing IMAGE file: {file.name}")

    def visit_video_file(self, file: VideoFile) -> None:
        print(f"Compressing VIDEO file: {file.name}")


# 3. Virus Scanning Visitor
class VirusScanningVisitor(FileSystemVisitor):

    def visit_text_file(self, file: TextFile) -> None:
        print(f"Scanning TEXT file: {file.name}")

    def visit_image_file(self, file: ImageFile) -> None:
        print(f"Scanning IMAGE file: {file.name}")

    def visit_video_file(self, file: VideoFile) -> None:
        print(f"Scanning VIDEO file: {file.name}")


# Main Execution
def main():
    img1: FileSystemItem = ImageFile("sample.jpg")

    img1.accept(SizeCalculationVisitor())
    img1.accept(CompressionVisitor())
    img1.accept(VirusScanningVisitor())

    vid1: FileSystemItem = VideoFile("test.mp4")
    vid1.accept(CompressionVisitor())


if __name__ == "__main__":
    main()
