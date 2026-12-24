from device.IAudioOutputDevice import IAudioOutputDevice
from external.HeadphonesAPI import HeadphonesAPI
from models.Song import Song


class HeadphonesAdapter(IAudioOutputDevice):

    def __init__(self, api: HeadphonesAPI):
        self.__headphones_api = api

    def play_audio(self, song: Song) -> None:
        payload = f"{song.title} by {song.artist}"
        self.__headphones_api.play_sound_via_jack(payload)
