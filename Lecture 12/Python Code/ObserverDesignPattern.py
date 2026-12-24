from abc import ABC, abstractmethod


class ISubscriber(ABC):

    @abstractmethod
    def update(self) -> None:
        pass


# Observable interface: a YouTube channel interface
class IChannel(ABC):

    @abstractmethod
    def subscribe(self, subscriber: ISubscriber) -> None:
        pass

    @abstractmethod
    def unsubscribe(self, subscriber: ISubscriber) -> None:
        pass

    @abstractmethod
    def notify_subscribers(self) -> None:
        pass


# Concrete Subject: a YouTube channel that observers can subscribe to
class Channel(IChannel):

    def __init__(self, name: str):
        self.__name = name
        self.__subscribers: list[ISubscriber] = []
        self.__latest_video: str | None = None

    def subscribe(self, subscriber: ISubscriber) -> None:
        if subscriber not in self.__subscribers:
            self.__subscribers.append(subscriber)

    def unsubscribe(self, subscriber: ISubscriber) -> None:
        if subscriber in self.__subscribers:
            self.__subscribers.remove(subscriber)

    def notify_subscribers(self) -> None:
        for sub in self.__subscribers:
            sub.update()

    def upload_video(self, title: str) -> None:
        self.__latest_video = title
        print(f'\n[{self.__name} uploaded "{title}"]')
        self.notify_subscribers()

    def get_video_data(self) -> str:
        return f"\nCheckout our new Video : {self.__latest_video}\n"


# Concrete Observer: represents a subscriber to the channel
class Subscriber(ISubscriber):

    def __init__(self, name: str, channel: Channel):
        self.__name = name
        self.__channel = channel

    def update(self) -> None:
        print(f"Hey {self.__name},{self.__channel.get_video_data()}")


# Main Execution
def main():
    # Create a channel and subscribers
    channel = Channel("CoderArmy")

    subs1 = Subscriber("Varun", channel)
    subs2 = Subscriber("Tarun", channel)

    # Varun and Tarun subscribe to CoderArmy
    channel.subscribe(subs1)
    channel.subscribe(subs2)

    # Upload a video: both Varun and Tarun are notified
    channel.upload_video("Observer Pattern Tutorial")

    # Varun unsubscribes; Tarun remains subscribed
    channel.unsubscribe(subs1)

    # Upload another video: only Tarun is notified
    channel.upload_video("Decorator Pattern Tutorial")


if __name__ == "__main__":
    main()
