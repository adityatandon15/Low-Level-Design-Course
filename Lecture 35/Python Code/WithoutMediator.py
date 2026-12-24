# Each User knows *all* the others directly.
# If you have N users, you wind up wiring N*(N–1)/2 connections,
# and every new feature (mute, private send, logging...) lives in User too.
class User:

    def __init__(self, n: str):
        self.__name = n
        self.__peers: list["User"] = []
        self.__muted_users: list[str] = []

    # must manually connect every pair → N^2 wiring
    def add_peer(self, u: "User") -> None:
        self.__peers.append(u)

    # duplication: everyone has its own mute list
    def mute(self, user_to_mute: str) -> None:
        self.__muted_users.append(user_to_mute)

    # broadcast to all peers
    def send(self, msg: str) -> None:
        print(f"[{self.__name} broadcasts]: {msg}")
        for peer in self.__peers:

            # if they have muted me dont send.
            if not peer.is_muted(self.__name):
                peer.receive(self.__name, msg)

    def is_muted(self, user_name: str) -> bool:
        for name in self.__muted_users:
            if name == user_name:
                return True
        return False

    # private send - duplicated in every class
    def send_to(self, target: "User", msg: str) -> None:
        print(f"[{self.__name}→{target.__name}]: {msg}")
        if not target.is_muted(self.__name):
            target.receive(self.__name, msg)

    def receive(self, from_user: str, msg: str) -> None:
        print(f"    {self.__name} got from {from_user}: {msg}")


# Main Execution
def main():
    # create users
    user1 = User("Rohan")
    user2 = User("Neha")
    user3 = User("Mohan")

    # wire up peers (each knows each other) → n*(n-1)/2 connections
    user1.add_peer(user2)
    user2.add_peer(user1)

    user1.add_peer(user3)
    user3.add_peer(user1)

    user2.add_peer(user3)
    user3.add_peer(user2)

    # mute example: Rohan mutes Mohan (Hence Rohan adds Mohan to its muted list).
    user1.mute("Mohan")

    # broadcast
    user1.send("Hello everyone!")

    # private
    user3.send_to(user2, "Hey Neha!")


if __name__ == "__main__":
    main()
