from device.IAudioOutputDevice import IAudioOutputDevice
from models.Song import Song


class AudioEngine:

    def __init__(self):
        self.__current_song: Song | None = None
        self.__song_is_paused = False

    def get_current_song_title(self) -> str:
        if self.__current_song is not None:
            return self.__current_song.title
        return ""

    @property
    def is_paused(self) -> bool:
        return self.__song_is_paused

    def play(self, aod: IAudioOutputDevice, song: Song | None) -> None:
        if song is None:
            raise RuntimeError("Cannot play a null song.")
        # Resume if same song was paused
        if self.__song_is_paused and song is self.__current_song:
            self.__song_is_paused = False
            print(f"Resuming song: {song.title}")
            aod.play_audio(song)
            return

        self.__current_song = song
        self.__song_is_paused = False
        print(f"Playing song: {song.title}")
        aod.play_audio(song)

    def pause(self) -> None:
        if self.__current_song is None:
            raise RuntimeError("No song is currently playing to pause.")
        if self.__song_is_paused:
            raise RuntimeError("Song is already paused.")
        self.__song_is_paused = True
        print(f"Pausing song: {self.__current_song.title}")
