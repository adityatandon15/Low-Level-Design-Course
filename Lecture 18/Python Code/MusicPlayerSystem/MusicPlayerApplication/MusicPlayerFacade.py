import threading

from core.AudioEngine import AudioEngine
from enums.DeviceType import DeviceType
from enums.PlayStrategyType import PlayStrategyType
from managers.DeviceManager import DeviceManager
from managers.PlaylistManager import PlaylistManager
from managers.StrategyManager import StrategyManager
from models.Playlist import Playlist
from models.Song import Song
from strategies.PlayStrategy import PlayStrategy


# Singleton
class MusicPlayerFacade:
    _instance: "MusicPlayerFacade | None" = None
    _lock = threading.Lock()

    # Treated as private: always use get_instance().
    def __init__(self):
        self.__loaded_playlist: Playlist | None = None
        self.__play_strategy: PlayStrategy | None = None
        self.__audio_engine = AudioEngine()

    @classmethod
    def get_instance(cls) -> "MusicPlayerFacade":
        with cls._lock:
            if cls._instance is None:
                cls._instance = cls()
            return cls._instance

    def connect_device(self, device_type: DeviceType) -> None:
        DeviceManager.get_instance().connect(device_type)

    def set_play_strategy(self, strategy_type: PlayStrategyType) -> None:
        self.__play_strategy = StrategyManager.get_instance().get_strategy(strategy_type)

    def load_playlist(self, name: str) -> None:
        self.__loaded_playlist = PlaylistManager.get_instance().get_playlist(name)
        if self.__play_strategy is None:
            raise RuntimeError("Play strategy not set before loading.")
        self.__play_strategy.set_playlist(self.__loaded_playlist)

    def play_song(self, song: Song) -> None:
        if not DeviceManager.get_instance().has_output_device():
            raise RuntimeError("No audio device connected.")
        device = DeviceManager.get_instance().get_output_device()
        self.__audio_engine.play(device, song)

    def pause_song(self, song: Song) -> None:
        if self.__audio_engine.get_current_song_title() != song.title:
            raise RuntimeError(f'Cannot pause "{song.title}"; not currently playing.')
        self.__audio_engine.pause()

    def play_all_tracks(self) -> None:
        if self.__loaded_playlist is None:
            raise RuntimeError("No playlist loaded.")
        while self.__play_strategy.has_next():
            next_song = self.__play_strategy.next()
            device = DeviceManager.get_instance().get_output_device()
            self.__audio_engine.play(device, next_song)
        print(f"Completed playlist: {self.__loaded_playlist.playlist_name}")

    def play_next_track(self) -> None:
        if self.__loaded_playlist is None:
            raise RuntimeError("No playlist loaded.")
        if self.__play_strategy.has_next():
            next_song = self.__play_strategy.next()
            device = DeviceManager.get_instance().get_output_device()
            self.__audio_engine.play(device, next_song)
        else:
            print(f"Completed playlist: {self.__loaded_playlist.playlist_name}")

    def play_previous_track(self) -> None:
        if self.__loaded_playlist is None:
            raise RuntimeError("No playlist loaded.")
        if self.__play_strategy.has_previous():
            prev_song = self.__play_strategy.previous()
            device = DeviceManager.get_instance().get_output_device()
            self.__audio_engine.play(device, prev_song)
        else:
            print(f"Completed playlist: {self.__loaded_playlist.playlist_name}")

    def enqueue_next(self, song: Song) -> None:
        self.__play_strategy.add_to_next(song)
