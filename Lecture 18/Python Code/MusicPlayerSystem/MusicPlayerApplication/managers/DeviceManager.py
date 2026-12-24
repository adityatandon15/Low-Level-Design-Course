import threading

from device.IAudioOutputDevice import IAudioOutputDevice
from enums.DeviceType import DeviceType
from factories.DeviceFactory import DeviceFactory


# Singleton
class DeviceManager:
    _instance: "DeviceManager | None" = None
    _lock = threading.Lock()

    # Treated as private: always use get_instance().
    def __init__(self):
        self.__current_output_device: IAudioOutputDevice | None = None

    @classmethod
    def get_instance(cls) -> "DeviceManager":
        with cls._lock:
            if cls._instance is None:
                cls._instance = cls()
            return cls._instance

    def connect(self, device_type: DeviceType) -> None:
        # The previous device (if any) is cleaned up by Python's garbage collector.
        self.__current_output_device = DeviceFactory.create_device(device_type)

        if device_type == DeviceType.BLUETOOTH:
            print("Bluetooth device connected ")
        elif device_type == DeviceType.WIRED:
            print("Wired device connected ")
        elif device_type == DeviceType.HEADPHONES:
            print("Headphones connected ")

    def get_output_device(self) -> IAudioOutputDevice:
        if self.__current_output_device is None:
            raise RuntimeError("No output device is connected.")
        return self.__current_output_device

    def has_output_device(self) -> bool:
        return self.__current_output_device is not None
