from abc import ABC, abstractmethod


# ============================
#   Notification & Decorators
# ============================


class INotification(ABC):

    @abstractmethod
    def get_content(self) -> str:
        pass


# Concrete Notification: simple text notification.
class SimpleNotification(INotification):

    def __init__(self, msg: str):
        self.__text = msg

    def get_content(self) -> str:
        return self.__text


# Abstract Decorator: wraps a Notification object.
class INotificationDecorator(INotification):

    def __init__(self, n: INotification):
        self._notification = n


# Decorator to add a timestamp to the content.
class TimestampDecorator(INotificationDecorator):

    def __init__(self, n: INotification):
        super().__init__(n)

    def get_content(self) -> str:
        return "[2025-04-13 14:22:00] " + self._notification.get_content()


# Decorator to append a signature to the content.
class SignatureDecorator(INotificationDecorator):

    def __init__(self, n: INotification, sig: str):
        super().__init__(n)
        self.__signature = sig

    def get_content(self) -> str:
        return self._notification.get_content() + f"\n-- {self.__signature}\n\n"


# ============================
#  Observer Pattern Components
# ============================


# Observer interface: each observer gets an update when a new notification arrives.
class IObserver(ABC):

    @abstractmethod
    def update(self) -> None:
        pass


class IObservable(ABC):

    @abstractmethod
    def add_observer(self, observer: IObserver) -> None:
        pass

    @abstractmethod
    def remove_observer(self, observer: IObserver) -> None:
        pass

    @abstractmethod
    def notify_observers(self) -> None:
        pass


# Concrete Observable
class NotificationObservable(IObservable):

    def __init__(self):
        self.__observers: list[IObserver] = []
        self.__current_notification: INotification | None = None

    def add_observer(self, obs: IObserver) -> None:
        self.__observers.append(obs)

    def remove_observer(self, obs: IObserver) -> None:
        if obs in self.__observers:
            self.__observers.remove(obs)

    def notify_observers(self) -> None:
        for obs in self.__observers:
            obs.update()

    # A method rather than a property setter, because it also notifies the observers.
    def set_notification(self, notification: INotification) -> None:
        self.__current_notification = notification
        self.notify_observers()

    @property
    def notification(self) -> INotification | None:
        return self.__current_notification

    def get_notification_content(self) -> str:
        return self.__current_notification.get_content()


# ============================
#     NotificationService
# ============================


# The NotificationService manages notifications. It keeps track of notifications.
# Any client code will interact with this service.

# Singleton class
class NotificationService:
    _instance: "NotificationService | None" = None

    # Treated as private: always use get_instance().
    def __init__(self):
        self.__observable = NotificationObservable()
        self.__notifications: list[INotification] = []

    @classmethod
    def get_instance(cls) -> "NotificationService":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    # Expose the observable so observers can attach.
    @property
    def observable(self) -> NotificationObservable:
        return self.__observable

    # Creates a new Notification and notifies observers.
    def send_notification(self, notification: INotification) -> None:
        self.__notifications.append(notification)
        self.__observable.set_notification(notification)


# ============================
#      ConcreteObservers
# ============================


class Logger(IObserver):

    # Python allows only one constructor, so the observable is an optional argument.
    # If it is not given, the one owned by NotificationService is used.
    def __init__(self, observable: NotificationObservable | None = None):
        if observable is None:
            observable = NotificationService.get_instance().observable
        self.__notification_observable = observable
        self.__notification_observable.add_observer(self)

    def update(self) -> None:
        print(f"Logging New Notification : \n{self.__notification_observable.get_notification_content()}")


# ============================
#  Strategy Pattern Components (Concrete Observer 2)
# ============================


class INotificationStrategy(ABC):

    @abstractmethod
    def send_notification(self, content: str) -> None:
        pass


class EmailStrategy(INotificationStrategy):

    def __init__(self, email_id: str):
        self.__email_id = email_id

    def send_notification(self, content: str) -> None:
        # Simulate the process of sending an email notification,
        # representing the dispatch of messages to users via email.
        print(f"Sending email Notification to: {self.__email_id}\n{content}")


class SMSStrategy(INotificationStrategy):

    def __init__(self, mobile_number: str):
        self.__mobile_number = mobile_number

    def send_notification(self, content: str) -> None:
        # Simulate the process of sending an SMS notification,
        # representing the dispatch of messages to users via SMS.
        print(f"Sending SMS Notification to: {self.__mobile_number}\n{content}")


class PopUpStrategy(INotificationStrategy):

    def send_notification(self, content: str) -> None:
        # Simulate the process of sending popup notification.
        print(f"Sending Popup Notification: \n{content}")


class NotificationEngine(IObserver):

    # With no argument, the engine uses the observable owned by NotificationService and
    # registers itself. If an observable is given, the client registers the engine.
    def __init__(self, observable: NotificationObservable | None = None):
        if observable is None:
            self.__notification_observable = NotificationService.get_instance().observable
            self.__notification_observable.add_observer(self)
        else:
            self.__notification_observable = observable
        self.__notification_strategies: list[INotificationStrategy] = []

    def add_notification_strategy(self, ns: INotificationStrategy) -> None:
        self.__notification_strategies.append(ns)

    # Can have remove_notification_strategy as well.

    def update(self) -> None:
        notification_content = self.__notification_observable.get_notification_content()
        for strategy in self.__notification_strategies:
            strategy.send_notification(notification_content)


# Main Execution
def main():
    # Create NotificationService.
    notification_service = NotificationService.get_instance()

    # Create Logger Observer (it registers itself with the observable)
    logger = Logger()

    # Create NotificationEngine observers.
    notification_engine = NotificationEngine()

    notification_engine.add_notification_strategy(EmailStrategy("random.person@gmail.com"))
    notification_engine.add_notification_strategy(SMSStrategy("+91 9876543210"))
    notification_engine.add_notification_strategy(PopUpStrategy())

    # Create a notification with decorators.
    notification: INotification = SimpleNotification("Your order has been shipped!")
    notification = TimestampDecorator(notification)
    notification = SignatureDecorator(notification, "Customer Care")

    notification_service.send_notification(notification)


if __name__ == "__main__":
    main()
