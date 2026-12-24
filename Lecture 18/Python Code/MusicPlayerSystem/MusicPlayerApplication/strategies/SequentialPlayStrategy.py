from models.Playlist import Playlist
from models.Song import Song
from strategies.PlayStrategy import PlayStrategy


class SequentialPlayStrategy(PlayStrategy):

    def __init__(self):
        self.__current_playlist: Playlist | None = None
        self.__current_index = -1

    def set_playlist(self, playlist: Playlist) -> None:
        self.__current_playlist = playlist
        self.__current_index = -1

    def has_next(self) -> bool:
        return (self.__current_index + 1) < self.__current_playlist.get_size()

    # Next in Loop
    def next(self) -> Song:
        if self.__current_playlist is None or self.__current_playlist.get_size() == 0:
            raise RuntimeError("No playlist loaded or playlist is empty.")
        self.__current_index = self.__current_index + 1
        return self.__current_playlist.songs[self.__current_index]

    def has_previous(self) -> bool:
        return self.__current_index - 1 > 0

    # previous in Loop
    def previous(self) -> Song:
        if self.__current_playlist is None or self.__current_playlist.get_size() == 0:
            raise RuntimeError("No playlist loaded or playlist is empty.")
        self.__current_index = self.__current_index - 1
        return self.__current_playlist.songs[self.__current_index]
