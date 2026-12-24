class SimpleSingleton:
    _instance: "SimpleSingleton | None" = None

    # Python has no private constructors. By convention, clients must never call
    # SimpleSingleton() directly and should always use get_instance().
    def __init__(self):
        print("Singleton Constructor called")

    @classmethod
    def get_instance(cls) -> "SimpleSingleton":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance


# Main Execution
def main():
    s1 = SimpleSingleton.get_instance()
    s2 = SimpleSingleton.get_instance()

    print(s1 is s2)


if __name__ == "__main__":
    main()
