import threading

from models.Playlist import Playlist
from models.Song import Song


# Singleton
class PlaylistManager:
    _instance: "PlaylistManager | None" = None
    _lock = threading.Lock()

    # Treated as private: always use get_instance().
    def __init__(self):
        self.__playlists: dict[str, Playlist] = {}

    @classmethod
    def get_instance(cls) -> "PlaylistManager":
        with cls._lock:
            if cls._instance is None:
                cls._instance = cls()
            return cls._instance

    def create_playlist(self, name: str) -> None:
        if name in self.__playlists:
            raise RuntimeError(f'Playlist "{name}" already exists.')
        self.__playlists[name] = Playlist(name)

    def add_song_to_playlist(self, playlist_name: str, song: Song) -> None:
        if playlist_name not in self.__playlists:
            raise RuntimeError(f'Playlist "{playlist_name}" not found.')
        self.__playlists[playlist_name].add_song_to_playlist(song)

    def get_playlist(self, name: str) -> Playlist:
        if name not in self.__playlists:
            raise RuntimeError(f'Playlist "{name}" not found.')
        return self.__playlists[name]
