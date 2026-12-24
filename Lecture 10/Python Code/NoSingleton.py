class NoSingleton:

    def __init__(self):
        print("Singleton Constructor called. New Object created.")


# Main Execution
def main():
    s1 = NoSingleton()
    s2 = NoSingleton()

    print(s1 is s2)


if __name__ == "__main__":
    main()
