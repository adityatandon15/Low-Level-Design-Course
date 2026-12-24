from device.IAudioOutputDevice import IAudioOutputDevice
from external.WiredSpeakerAPI import WiredSpeakerAPI
from models.Song import Song


class WiredSpeakerAdapter(IAudioOutputDevice):

    def __init__(self, api: WiredSpeakerAPI):
        self.__wired_api = api

    def play_audio(self, song: Song) -> None:
        payload = f"{song.title} by {song.artist}"
        self.__wired_api.play_sound_via_cable(payload)
