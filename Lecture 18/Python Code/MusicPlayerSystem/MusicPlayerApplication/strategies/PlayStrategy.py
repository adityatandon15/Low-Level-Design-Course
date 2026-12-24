from abc import ABC, abstractmethod

from models.Playlist import Playlist
from models.Song import Song


class PlayStrategy(ABC):

    @abstractmethod
    def set_playlist(self, playlist: Playlist) -> None:
        pass

    @abstractmethod
    def next(self) -> Song:
        pass

    @abstractmethod
    def has_next(self) -> bool:
        pass

    @abstractmethod
    def previous(self) -> Song:
        pass

    @abstractmethod
    def has_previous(self) -> bool:
        pass

    # Not abstract: only strategies that support a queue need to override it.
    def add_to_next(self, song: Song) -> None:
        pass
