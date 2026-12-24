import threading


class ThreadSafeDoubleLockingSingleton:
    _instance: "ThreadSafeDoubleLockingSingleton | None" = None
    _lock = threading.Lock()

    # Treated as private: always use get_instance().
    def __init__(self):
        print("Singleton Constructor Called!")

    # Double check locking..
    @classmethod
    def get_instance(cls) -> "ThreadSafeDoubleLockingSingleton":
        if cls._instance is None:  # First check (no locking)
            with cls._lock:  # Lock only if needed
                if cls._instance is None:  # Second check (after acquiring lock)
                    cls._instance = cls()
        return cls._instance


# Main Execution
def main():
    s1 = ThreadSafeDoubleLockingSingleton.get_instance()
    s2 = ThreadSafeDoubleLockingSingleton.get_instance()

    print(s1 is s2)


if __name__ == "__main__":
    main()
