import threading


class ThreadSafeLockingSingleton:
    _instance: "ThreadSafeLockingSingleton | None" = None
    _lock = threading.Lock()

    # Treated as private: always use get_instance().
    def __init__(self):
        print("Singleton Constructor Called!")

    @classmethod
    def get_instance(cls) -> "ThreadSafeLockingSingleton":
        with cls._lock:  # Lock for thread safety
            if cls._instance is None:
                cls._instance = cls()
            return cls._instance


# Main Execution
def main():
    s1 = ThreadSafeLockingSingleton.get_instance()
    s2 = ThreadSafeLockingSingleton.get_instance()

    print(s1 is s2)


if __name__ == "__main__":
    main()
