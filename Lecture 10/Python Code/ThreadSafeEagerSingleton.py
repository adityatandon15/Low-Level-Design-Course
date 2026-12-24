class ThreadSafeEagerSingleton:
    _instance: "ThreadSafeEagerSingleton"

    # Treated as private: always use get_instance().
    def __init__(self):
        print("Singleton Constructor Called!")

    @classmethod
    def get_instance(cls) -> "ThreadSafeEagerSingleton":
        return cls._instance


# Eager initialization: the instance is created as soon as the module is loaded.
# This is done right after the class body, since the class does not exist before that.
ThreadSafeEagerSingleton._instance = ThreadSafeEagerSingleton()


# Main Execution
def main():
    s1 = ThreadSafeEagerSingleton.get_instance()
    s2 = ThreadSafeEagerSingleton.get_instance()

    print(s1 is s2)


if __name__ == "__main__":
    main()
