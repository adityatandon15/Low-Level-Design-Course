from device.BluetoothSpeakerAdapter import BluetoothSpeakerAdapter
from device.HeadphonesAdapter import HeadphonesAdapter
from device.IAudioOutputDevice import IAudioOutputDevice
from device.WiredSpeakerAdapter import WiredSpeakerAdapter
from enums.DeviceType import DeviceType
from external.BluetoothSpeakerAPI import BluetoothSpeakerAPI
from external.HeadphonesAPI import HeadphonesAPI
from external.WiredSpeakerAPI import WiredSpeakerAPI


class DeviceFactory:

    @staticmethod
    def create_device(device_type: DeviceType) -> IAudioOutputDevice:
        if device_type == DeviceType.BLUETOOTH:
            return BluetoothSpeakerAdapter(BluetoothSpeakerAPI())
        elif device_type == DeviceType.WIRED:
            return WiredSpeakerAdapter(WiredSpeakerAPI())
        else:  # HEADPHONES
            return HeadphonesAdapter(HeadphonesAPI())
