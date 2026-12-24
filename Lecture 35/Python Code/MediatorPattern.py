from abc import ABC, abstractmethod


# ─────────────── Mediator Interface ───────────────
class IMediator(ABC):

    @abstractmethod
    def register_colleague(self, c: "Colleague") -> None:
        pass

    @abstractmethod
    def send(self, from_user: str, msg: str) -> None:
        pass

    @abstractmethod
    def send_private(self, from_user: str, to_user: str, msg: str) -> None:
        pass


# ─────────────── Colleague Interface ───────────────
class Colleague(ABC):

    def __init__(self, m: IMediator):
        self._mediator = m
        self._mediator.register_colleague(self)

    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def send(self, msg: str) -> None:
        pass

    @abstractmethod
    def send_private(self, to_user: str, msg: str) -> None:
        pass

    @abstractmethod
    def receive(self, from_user: str, msg: str) -> None:
        pass


# ─────────────── Concrete Mediator ───────────────
class ChatMediator(IMediator):

    def __init__(self):
        self.__colleagues: list[Colleague] = []
        self.__mutes: list[tuple[str, str]] = []  # (muter, muted)

    def register_colleague(self, c: Colleague) -> None:
        self.__colleagues.append(c)

    def mute(self, who: str, whom: str) -> None:
        self.__mutes.append((who, whom))

    def send(self, from_user: str, msg: str) -> None:
        print(f"[{from_user} broadcasts]: {msg}")
        for c in self.__colleagues:
            # Don't send msg to itself.
            if c.get_name() == from_user:
                continue

            is_muted = False
            # Ignore if person is muted
            for muter, muted in self.__mutes:
                if from_user == muted and c.get_name() == muter:
                    is_muted = True
                    break
            if not is_muted:
                c.receive(from_user, msg)

    def send_private(self, from_user: str, to_user: str, msg: str) -> None:
        print(f"[{from_user}→{to_user}]: {msg}")
        for c in self.__colleagues:
            if c.get_name() == to_user:
                for muter, muted in self.__mutes:
                    # Dont send if muted
                    if from_user == muted and to_user == muter:
                        print("\n[Message is muted]\n")
                        return
                c.receive(from_user, msg)
                return
        print(f'[Mediator] User "{to_user}" not found]')


# ─────────────── Concrete Colleague ───────────────
class User(Colleague):

    def __init__(self, n: str, m: IMediator):
        super().__init__(m)
        self.__name = n

    def get_name(self) -> str:
        return self.__name

    def send(self, msg: str) -> None:
        self._mediator.send(self.__name, msg)

    def send_private(self, to_user: str, msg: str) -> None:
        self._mediator.send_private(self.__name, to_user, msg)

    def receive(self, from_user: str, msg: str) -> None:
        print(f"    {self.__name} got from {from_user}: {msg}")


# ─────────────── Demo ───────────────
def main():
    chat_room = ChatMediator()

    user1 = User("Rohan", chat_room)
    user2 = User("Neha", chat_room)
    user3 = User("Mohan", chat_room)

    # Rohan mutes Mohan
    chat_room.mute("Rohan", "Mohan")

    # broadcast from Rohan
    user1.send("Hello Everyone!")

    # private from Mohan to Neha
    user3.send_private("Neha", "Hey Neha!")


if __name__ == "__main__":
    main()
