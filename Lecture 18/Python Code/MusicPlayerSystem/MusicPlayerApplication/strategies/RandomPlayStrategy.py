import random

from models.Playlist import Playlist
from models.Song import Song
from strategies.PlayStrategy import PlayStrategy


class RandomPlayStrategy(PlayStrategy):

    def __init__(self):
        self.__current_playlist: Playlist | None = None
        self.__remaining_songs: list[Song] = []
        self.__history: list[Song] = []  # used as a stack

    def set_playlist(self, playlist: Playlist) -> None:
        self.__current_playlist = playlist
        if self.__current_playlist is None or self.__current_playlist.get_size() == 0:
            return

        self.__remaining_songs = list(self.__current_playlist.songs)
        self.__history = []

    def has_next(self) -> bool:
        return self.__current_playlist is not None and len(self.__remaining_songs) > 0

    # Next in Loop
    def next(self) -> Song:
        if self.__current_playlist is None or self.__current_playlist.get_size() == 0:
            raise RuntimeError("No playlist loaded or playlist is empty.")
        if not self.__remaining_songs:
            raise RuntimeError("No songs left to play")

        idx = random.randrange(len(self.__remaining_songs))
        selected_song = self.__remaining_songs[idx]

        # Remove the selected_song from the list. (Swap and pop to remove in O(1))
        self.__remaining_songs[idx] = self.__remaining_songs[-1]
        self.__remaining_songs.pop()

        self.__history.append(selected_song)
        return selected_song

    def has_previous(self) -> bool:
        return len(self.__history) > 0

    def previous(self) -> Song:
        if not self.__history:
            raise RuntimeError("No previous song available.")

        song = self.__history.pop()
        return song
