from device.IAudioOutputDevice import IAudioOutputDevice
from external.BluetoothSpeakerAPI import BluetoothSpeakerAPI
from models.Song import Song


class BluetoothSpeakerAdapter(IAudioOutputDevice):

    def __init__(self, api: BluetoothSpeakerAPI):
        self.__bluetooth_api = api

    def play_audio(self, song: Song) -> None:
        payload = f"{song.title} by {song.artist}"
        self.__bluetooth_api.play_sound_via_bluetooth(payload)
