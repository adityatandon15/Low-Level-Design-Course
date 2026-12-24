from models.Song import Song


class Playlist:

    def __init__(self, name: str):
        self.__playlist_name = name
        self.__song_list: list[Song] = []

    @property
    def playlist_name(self) -> str:
        return self.__playlist_name

    @property
    def songs(self) -> list[Song]:
        return self.__song_list

    def get_size(self) -> int:
        return len(self.__song_list)

    def add_song_to_playlist(self, song: Song | None) -> None:
        if song is None:
            raise RuntimeError("Cannot add null song to playlist.")
        self.__song_list.append(song)
