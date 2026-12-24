import threading

from enums.PlayStrategyType import PlayStrategyType
from strategies.CustomQueueStrategy import CustomQueueStrategy
from strategies.PlayStrategy import PlayStrategy
from strategies.RandomPlayStrategy import RandomPlayStrategy
from strategies.SequentialPlayStrategy import SequentialPlayStrategy


# Singleton
class StrategyManager:
    _instance: "StrategyManager | None" = None
    _lock = threading.Lock()

    # Treated as private: always use get_instance().
    def __init__(self):
        self.__sequential_strategy = SequentialPlayStrategy()
        self.__random_strategy = RandomPlayStrategy()
        self.__custom_queue_strategy = CustomQueueStrategy()

    @classmethod
    def get_instance(cls) -> "StrategyManager":
        with cls._lock:
            if cls._instance is None:
                cls._instance = cls()
            return cls._instance

    def get_strategy(self, type: PlayStrategyType) -> PlayStrategy:
        if type == PlayStrategyType.SEQUENTIAL:
            return self.__sequential_strategy
        elif type == PlayStrategyType.RANDOM:
            return self.__random_strategy
        else:
            return self.__custom_queue_strategy
