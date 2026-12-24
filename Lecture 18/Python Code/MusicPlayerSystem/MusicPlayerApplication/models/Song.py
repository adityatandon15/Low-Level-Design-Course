class Song:

    def __init__(self, title: str, artist: str, file_path: str):
        self.__title = title
        self.__artist = artist
        self.__file_path = file_path

    @property
    def title(self) -> str:
        return self.__title

    @property
    def artist(self) -> str:
        return self.__artist

    @property
    def file_path(self) -> str:
        return self.__file_path
