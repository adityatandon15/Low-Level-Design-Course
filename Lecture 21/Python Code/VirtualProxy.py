from abc import ABC, abstractmethod


class IImage(ABC):

    @abstractmethod
    def display(self) -> None:
        pass


class RealImage(IImage):

    def __init__(self, file: str):
        self.__filename = file
        print(f"[RealImage] Loading image from disk: {self.__filename}")

    def display(self) -> None:
        print(f"[RealImage] Displaying {self.__filename}")


# Virtual proxy: creates the expensive RealImage only when it is first needed
class ImageProxy(IImage):

    def __init__(self, file: str):
        self.__filename = file
        self.__real_image: RealImage | None = None

    def display(self) -> None:
        if self.__real_image is None:
            self.__real_image = RealImage(self.__filename)
        self.__real_image.display()


# Main Execution
def main():
    image1: IImage = ImageProxy("sample.jpg")
    image1.display()


if __name__ == "__main__":
    main()
