from collections import deque

from models.Playlist import Playlist
from models.Song import Song
from strategies.PlayStrategy import PlayStrategy


class CustomQueueStrategy(PlayStrategy):

    def __init__(self):
        self.__current_playlist: Playlist | None = None
        self.__current_index = -1
        self.__next_queue: deque[Song] = deque()
        self.__prev_stack: list[Song] = []

    def __next_sequential(self) -> Song:
        if self.__current_playlist.get_size() == 0:
            raise RuntimeError("Playlist is empty.")
        self.__current_index = self.__current_index + 1
        return self.__current_playlist.songs[self.__current_index]

    def __previous_sequential(self) -> Song:
        if self.__current_playlist.get_size() == 0:
            raise RuntimeError("Playlist is empty.")
        self.__current_index = self.__current_index - 1
        return self.__current_playlist.songs[self.__current_index]

    def set_playlist(self, playlist: Playlist) -> None:
        self.__current_playlist = playlist
        self.__current_index = -1
        self.__next_queue.clear()
        self.__prev_stack.clear()

    def has_next(self) -> bool:
        return (self.__current_index + 1) < self.__current_playlist.get_size()

    def next(self) -> Song:
        if self.__current_playlist is None or self.__current_playlist.get_size() == 0:
            raise RuntimeError("No playlist loaded or playlist is empty.")

        if self.__next_queue:
            s = self.__next_queue.popleft()
            self.__prev_stack.append(s)

            # update index to match queued song
            for i, song in enumerate(self.__current_playlist.songs):
                if song is s:
                    self.__current_index = i
                    break
            return s

        # Otherwise sequential
        return self.__next_sequential()

    def has_previous(self) -> bool:
        return self.__current_index - 1 > 0

    def previous(self) -> Song:
        if self.__current_playlist is None or self.__current_playlist.get_size() == 0:
            raise RuntimeError("No playlist loaded or playlist is empty.")

        if self.__prev_stack:
            s = self.__prev_stack.pop()

            # update index to match stacked song
            for i, song in enumerate(self.__current_playlist.songs):
                if song is s:
                    self.__current_index = i
                    break
            return s

        # Otherwise sequential
        return self.__previous_sequential()

    def add_to_next(self, song: Song | None) -> None:
        if song is None:
            raise RuntimeError("Cannot enqueue null song.")
        self.__next_queue.append(song)
