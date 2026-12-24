import math
import time
from abc import ABC, abstractmethod
from datetime import datetime
from enum import Enum, auto


# -------------------- Observer Pattern -------------------- #


# Observer Pattern: Interface for notification observers
class NotificationObserver(ABC):

    @abstractmethod
    def update(self, message: str) -> None:
        pass


# Concrete observer
class UserNotificationObserver(NotificationObserver):

    def __init__(self, id: str):
        self.__user_id = id

    def update(self, message: str) -> None:
        print(f"Notification for user {self.__user_id}: {message}")


# Observable for Observer Pattern
class NotificationService:
    # Singleton Pattern
    _instance: "NotificationService | None" = None

    # Treated as private: always use get_instance().
    def __init__(self):
        self.__observers: dict[str, NotificationObserver] = {}

    @classmethod
    def get_instance(cls) -> "NotificationService":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def register_observer(self, user_id: str, observer: NotificationObserver) -> None:
        self.__observers[user_id] = observer

    def remove_observer(self, user_id: str) -> None:
        self.__observers.pop(user_id, None)

    def notify_user(self, user_id: str, message: str) -> None:
        if user_id in self.__observers:
            self.__observers[user_id].update(message)

    def notify_all(self, message: str) -> None:
        for observer in self.__observers.values():
            observer.update(message)


# -------------------- Basic Models -------------------- #


# Gender enum
class Gender(Enum):
    MALE = auto()
    FEMALE = auto()
    NON_BINARY = auto()
    OTHER = auto()


# Location class
class Location:

    def __init__(self, lat: float = 0.0, lon: float = 0.0):
        self.__latitude = lat
        self.__longitude = lon

    @property
    def latitude(self) -> float:
        return self.__latitude

    @latitude.setter
    def latitude(self, lat: float) -> None:
        self.__latitude = lat

    @property
    def longitude(self) -> float:
        return self.__longitude

    @longitude.setter
    def longitude(self, lon: float) -> None:
        self.__longitude = lon

    # Calculate distance in kilometers between two locations using Haversine formula
    def distance_in_km(self, other: "Location") -> float:
        earth_radius_km = 6371.0
        d_lat = (other.latitude - self.__latitude) * math.pi / 180.0
        d_lon = (other.longitude - self.__longitude) * math.pi / 180.0

        a = (
            math.sin(d_lat / 2) * math.sin(d_lat / 2)
            + math.cos(self.__latitude * math.pi / 180.0) * math.cos(other.latitude * math.pi / 180.0)
            * math.sin(d_lon / 2) * math.sin(d_lon / 2)
        )
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        return earth_radius_km * c


# Interest class
class Interest:

    def __init__(self, n: str = "", c: str = ""):
        self.__name = n
        self.__category = c

    @property
    def name(self) -> str:
        return self.__name

    @property
    def category(self) -> str:
        return self.__category


# Preference class
class Preference:

    def __init__(self):
        self.__interested_in: list[Gender] = []
        self.__min_age = 18
        self.__max_age = 100
        self.__max_distance = 100.0  # in kilometers
        self.__interests: list[str] = []

    def add_gender_preference(self, gender: Gender) -> None:
        self.__interested_in.append(gender)

    def remove_gender_preference(self, gender: Gender) -> None:
        if gender in self.__interested_in:
            self.__interested_in.remove(gender)

    def set_age_range(self, min: int, max: int) -> None:
        self.__min_age = min
        self.__max_age = max

    def add_interest(self, interest: str) -> None:
        self.__interests.append(interest)

    def remove_interest(self, interest: str) -> None:
        if interest in self.__interests:
            self.__interests.remove(interest)

    def is_interested_in_gender(self, gender: Gender) -> bool:
        return gender in self.__interested_in

    def is_age_in_range(self, age: int) -> bool:
        return self.__min_age <= age <= self.__max_age

    def is_distance_acceptable(self, distance: float) -> bool:
        return distance <= self.__max_distance

    @property
    def interests(self) -> list[str]:
        return self.__interests

    @property
    def interested_genders(self) -> list[Gender]:
        return self.__interested_in

    @property
    def min_age(self) -> int:
        return self.__min_age

    @property
    def max_age(self) -> int:
        return self.__max_age

    @property
    def max_distance(self) -> float:
        return self.__max_distance

    @max_distance.setter
    def max_distance(self, distance: float) -> None:
        self.__max_distance = distance


# -------------------- Message System -------------------- #


# Message class
class Message:

    def __init__(self, sender: str, msg: str):
        self.__sender_id = sender
        self.__content = msg
        self.__timestamp = int(time.time() * 1000)  # in milliseconds

    @property
    def sender_id(self) -> str:
        return self.__sender_id

    @property
    def content(self) -> str:
        return self.__content

    @property
    def timestamp(self) -> int:
        return self.__timestamp

    def get_formatted_time(self) -> str:
        return datetime.fromtimestamp(self.__timestamp / 1000).strftime("%Y-%m-%d %H:%M:%S")


# Chat room class
class ChatRoom:

    def __init__(self, room_id: str, user1_id: str, user2_id: str):
        self.__id = room_id
        self.__participant_ids: list[str] = [user1_id, user2_id]
        self.__messages: list[Message] = []

    @property
    def id(self) -> str:
        return self.__id

    def add_message(self, sender_id: str, content: str) -> None:
        msg = Message(sender_id, content)
        self.__messages.append(msg)

    def has_participant(self, user_id: str) -> bool:
        return user_id in self.__participant_ids

    @property
    def messages(self) -> list[Message]:
        return self.__messages

    @property
    def participants(self) -> list[str]:
        return self.__participant_ids

    def display_chat(self) -> None:
        print(f"===== Chat Room: {self.__id} =====")
        for msg in self.__messages:
            print(f"[{msg.get_formatted_time()}] {msg.sender_id}: {msg.content}")
        print("=========================")


# -------------------- Profile System -------------------- #


# Profile class
class UserProfile:

    def __init__(self):
        self.__name = ""
        self.__age = 0
        self.__gender = Gender.OTHER
        self.__bio: str | None = None
        self.__photos: list[str] = []
        self.__interests: list[Interest] = []
        self.__location = Location()

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, n: str) -> None:
        self.__name = n

    @property
    def age(self) -> int:
        return self.__age

    @age.setter
    def age(self, a: int) -> None:
        self.__age = a

    @property
    def gender(self) -> Gender:
        return self.__gender

    @gender.setter
    def gender(self, g: Gender) -> None:
        self.__gender = g

    @property
    def bio(self) -> str | None:
        return self.__bio

    @bio.setter
    def bio(self, b: str) -> None:
        self.__bio = b

    def add_photo(self, photo_url: str) -> None:
        self.__photos.append(photo_url)

    def remove_photo(self, photo_url: str) -> None:
        if photo_url in self.__photos:
            self.__photos.remove(photo_url)

    def add_interest(self, name: str, category: str) -> None:
        interest = Interest(name, category)
        self.__interests.append(interest)

    def remove_interest(self, name: str) -> None:
        self.__interests = [i for i in self.__interests if i.name != name]

    @property
    def location(self) -> Location:
        return self.__location

    @location.setter
    def location(self, loc: Location) -> None:
        self.__location = loc

    @property
    def photos(self) -> list[str]:
        return self.__photos

    @property
    def interests(self) -> list[Interest]:
        return self.__interests

    def display(self) -> None:
        print("===== Profile =====")
        print(f"Name: {self.__name}")
        print(f"Age: {self.__age}")
        print("Gender: ", end="")
        if self.__gender == Gender.MALE:
            print("Male", end="")
        elif self.__gender == Gender.FEMALE:
            print("Female", end="")
        elif self.__gender == Gender.NON_BINARY:
            print("Non-binary", end="")
        elif self.__gender == Gender.OTHER:
            print("Other", end="")
        print()
        print(f"Bio: {self.__bio}")
        print("Photos: ", end="")
        for photo in self.__photos:
            print(photo, end=", ")
        print()
        print("Interests: ", end="")
        for i in self.__interests:
            print(f"{i.name} ({i.category})", end=", ")
        print()
        print(f"Location: {self.__location.latitude}, {self.__location.longitude}")
        print("===================")


# -------------------- User System -------------------- #


# Swipe action enum
class SwipeAction(Enum):
    LEFT = auto()  # Dislike
    RIGHT = auto()  # Like


# User class
class User:

    def __init__(self, user_id: str):
        self.__id = user_id
        self.__profile = UserProfile()
        self.__preference = Preference()
        self.__swipe_history: dict[str, SwipeAction] = {}  # user_id -> action
        self.__notification_observer: NotificationObserver = UserNotificationObserver(user_id)
        NotificationService.get_instance().register_observer(user_id, self.__notification_observer)

    @property
    def id(self) -> str:
        return self.__id

    @property
    def profile(self) -> UserProfile:
        return self.__profile

    @property
    def preference(self) -> Preference:
        return self.__preference

    def swipe(self, other_user_id: str, action: SwipeAction) -> None:
        self.__swipe_history[other_user_id] = action

    def has_liked(self, other_user_id: str) -> bool:
        return self.__swipe_history.get(other_user_id) == SwipeAction.RIGHT

    def has_disliked(self, other_user_id: str) -> bool:
        return self.__swipe_history.get(other_user_id) == SwipeAction.LEFT

    def has_interacted_with(self, other_user_id: str) -> bool:
        return other_user_id in self.__swipe_history

    def display_profile(self) -> None:  # Principle of least knowledge
        self.__profile.display()


# -------------------- Location Service -------------------- #


# Strategy Pattern: Location service strategy interface
class LocationStrategy(ABC):

    @abstractmethod
    def find_nearby_users(self, location: Location, max_distance: float, all_users: list[User]) -> list[User]:
        pass


# Concrete strategy: Basic location strategy
class BasicLocationStrategy(LocationStrategy):

    def find_nearby_users(self, location: Location, max_distance: float, all_users: list[User]) -> list[User]:
        nearby_users: list[User] = []
        for user in all_users:
            distance = location.distance_in_km(user.profile.location)
            if distance <= max_distance:
                nearby_users.append(user)
        return nearby_users


# Location service with Strategy Pattern
class LocationService:
    # Singleton Pattern
    _instance: "LocationService | None" = None

    # Treated as private: always use get_instance().
    def __init__(self):
        self.__strategy: LocationStrategy = BasicLocationStrategy()

    @classmethod
    def get_instance(cls) -> "LocationService":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def set_strategy(self, new_strategy: LocationStrategy) -> None:
        self.__strategy = new_strategy

    def find_nearby_users(self, location: Location, max_distance: float, all_users: list[User]) -> list[User]:
        return self.__strategy.find_nearby_users(location, max_distance, all_users)


# -------------------- Matching System -------------------- #


class MatcherType(Enum):
    BASIC = auto()
    INTERESTS_BASED = auto()
    LOCATION_BASED = auto()


# Matcher interface
class Matcher(ABC):

    @abstractmethod
    def calculate_match_score(self, user1: User, user2: User) -> float:
        pass


# Concrete matcher: Basic matcher
class BasicMatcher(Matcher):

    def calculate_match_score(self, user1: User, user2: User) -> float:
        # Basic scoring, just check if preferences align
        user1_likes_user2_gender = user1.preference.is_interested_in_gender(user2.profile.gender)
        user2_likes_user1_gender = user2.preference.is_interested_in_gender(user1.profile.gender)

        if not user1_likes_user2_gender or not user2_likes_user1_gender:
            return 0.0

        # Check age preference
        user1_likes_user2_age = user1.preference.is_age_in_range(user2.profile.age)
        user2_likes_user1_age = user2.preference.is_age_in_range(user1.profile.age)

        if not user1_likes_user2_age or not user2_likes_user1_age:
            return 0.0

        # Check distance preference
        distance = user1.profile.location.distance_in_km(user2.profile.location)
        user1_likes_user2_distance = user1.preference.is_distance_acceptable(distance)
        user2_likes_user1_distance = user2.preference.is_distance_acceptable(distance)

        if not user1_likes_user2_distance or not user2_likes_user1_distance:
            return 0.0

        # If all basic criteria match, return a base score
        return 0.5  # 50% match


# Concrete matcher: Interests-based matcher
class InterestsBasedMatcher(Matcher):

    def calculate_match_score(self, user1: User, user2: User) -> float:
        # First, check basic compatibility
        basic_matcher = BasicMatcher()
        base_score = basic_matcher.calculate_match_score(user1, user2)

        if base_score == 0.0:
            return 0.0  # No need to continue if basic criteria don't match

        # Calculate score based on shared interests
        user1_interest_names: list[str] = []
        for interest in user1.profile.interests:
            user1_interest_names.append(interest.name)

        shared_interests = 0
        for interest in user2.profile.interests:
            if interest.name in user1_interest_names:
                shared_interests += 1

        # Bonus score based on shared interests (up to 0.5 additional points)
        max_interests = max(len(user1.profile.interests), len(user2.profile.interests))
        interest_score = 0.5 * (shared_interests / max_interests) if max_interests > 0 else 0.0

        return base_score + interest_score


# Concrete matcher: Location-based matcher
class LocationBasedMatcher(Matcher):

    def calculate_match_score(self, user1: User, user2: User) -> float:
        # First, check interests-based compatibility
        interests_matcher = InterestsBasedMatcher()
        base_score = interests_matcher.calculate_match_score(user1, user2)

        if base_score == 0.0:
            return 0.0  # No need to continue if basic criteria don't match

        # Calculate score based on proximity
        distance = user1.profile.location.distance_in_km(user2.profile.location)
        max_distance = min(user1.preference.max_distance, user2.preference.max_distance)

        # Closer is better, score decreases with distance (up to 0.2 additional points)
        proximity_score = 0.2 * (1.0 - (distance / max_distance)) if max_distance > 0 else 0.0

        return base_score + proximity_score


# Factory Pattern: Matcher factory
class MatcherFactory:

    @staticmethod
    def create_matcher(type: MatcherType) -> Matcher:
        if type == MatcherType.BASIC:
            return BasicMatcher()
        elif type == MatcherType.INTERESTS_BASED:
            return InterestsBasedMatcher()
        elif type == MatcherType.LOCATION_BASED:
            return LocationBasedMatcher()
        else:
            return BasicMatcher()


# -------------------- Dating App -------------------- #


# Facade Pattern: Dating app system
class DatingApp:
    # Singleton Pattern
    _instance: "DatingApp | None" = None

    # Treated as private: always use get_instance().
    def __init__(self):
        self.__users: list[User] = []
        self.__chat_rooms: list[ChatRoom] = []

        # Default to location-based matcher
        self.__matcher = MatcherFactory.create_matcher(MatcherType.LOCATION_BASED)

    @classmethod
    def get_instance(cls) -> "DatingApp":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def set_matcher(self, type: MatcherType) -> None:
        self.__matcher = MatcherFactory.create_matcher(type)

    def create_user(self, user_id: str) -> User:
        user = User(user_id)
        self.__users.append(user)
        return user

    def get_user_by_id(self, user_id: str) -> User | None:
        for user in self.__users:
            if user.id == user_id:
                return user
        return None

    def find_nearby_users(self, user_id: str, max_distance: float) -> list[User]:
        user = self.get_user_by_id(user_id)
        if user is None:
            return []

        # Find users within max_distance km
        nearby_users = LocationService.get_instance().find_nearby_users(
            user.profile.location, max_distance, self.__users
        )

        # Filter out the user themselves
        if user in nearby_users:
            nearby_users.remove(user)

        # Filter out users that don't match preferences or have already been swiped
        filtered_users: list[User] = []
        for other_user in nearby_users:
            # Skip users that have already been interacted with
            if not user.has_interacted_with(other_user.id):

                # Calculate match score
                score = self.__matcher.calculate_match_score(user, other_user)

                # If score is above 0, they meet basic preference criteria
                if score > 0:
                    filtered_users.append(other_user)

        return filtered_users

    def swipe(self, user_id: str, target_user_id: str, action: SwipeAction) -> bool:
        user = self.get_user_by_id(user_id)
        target_user = self.get_user_by_id(target_user_id)

        if user is None or target_user is None:
            print("User not found.")
            return False

        user.swipe(target_user_id, action)

        # Check if it's a match
        if action == SwipeAction.RIGHT and target_user.has_liked(user_id):
            # It's a match!
            chat_room_id = f"{user_id}_{target_user_id}"
            chat_room = ChatRoom(chat_room_id, user_id, target_user_id)
            self.__chat_rooms.append(chat_room)

            # Notify both users
            notification_service = NotificationService.get_instance()
            notification_service.notify_user(user_id, f"You have a new match with {target_user.profile.name}!")
            notification_service.notify_user(target_user_id, f"You have a new match with {user.profile.name}!")
            return True
        return False

    def get_chat_room(self, user1_id: str, user2_id: str) -> ChatRoom | None:
        for chat_room in self.__chat_rooms:
            if chat_room.has_participant(user1_id) and chat_room.has_participant(user2_id):
                return chat_room
        return None

    def send_message(self, sender_id: str, receiver_id: str, content: str) -> None:
        chat_room = self.get_chat_room(sender_id, receiver_id)
        if chat_room is None:
            print("No chat room found between these users.")
            return

        chat_room.add_message(sender_id, content)

        # Notify the receiver
        NotificationService.get_instance().notify_user(
            receiver_id, f"New message from {self.get_user_by_id(sender_id).profile.name}"
        )

    def display_user(self, user_id: str) -> None:
        user = self.get_user_by_id(user_id)
        if user is None:
            print("User not found.")
            return
        user.display_profile()

    def display_chat_room(self, user1_id: str, user2_id: str) -> None:
        chat_room = self.get_chat_room(user1_id, user2_id)
        if chat_room is None:
            print("No chat room found between these users.")
            return
        chat_room.display_chat()


# -------------------- Main -------------------- #


def main():
    # Get the dating app instance
    app = DatingApp.get_instance()

    # Create users
    user1 = app.create_user("user1")
    user2 = app.create_user("user2")

    # Set user1 profile
    profile1 = user1.profile
    profile1.name = "Rohan"
    profile1.age = 28
    profile1.gender = Gender.MALE
    profile1.bio = "I am a software developer"
    profile1.add_photo("rohan_photo1.jpg")
    profile1.add_interest("Coding", "Programming")
    profile1.add_interest("Travel", "Lifestyle")
    profile1.add_interest("Music", "Entertainment")

    # Setup user1 preferences
    pref1 = user1.preference
    pref1.add_gender_preference(Gender.FEMALE)
    pref1.set_age_range(25, 30)
    pref1.max_distance = 10.0
    pref1.add_interest("Coding")
    pref1.add_interest("Travel")

    # Setup user2 profile
    profile2 = user2.profile
    profile2.name = "Neha"
    profile2.age = 27
    profile2.gender = Gender.FEMALE
    profile2.bio = "Art teacher who loves painting and traveling."
    profile2.add_photo("neha_photo1.jpg")
    profile2.add_interest("Painting", "Art")
    profile2.add_interest("Travel", "Lifestyle")
    profile2.add_interest("Music", "Entertainment")

    # Setup user2 preferences
    pref2 = user2.preference
    pref2.add_gender_preference(Gender.MALE)
    pref2.set_age_range(27, 30)
    pref2.max_distance = 15.0
    pref2.add_interest("Coding")
    pref2.add_interest("Movies")

    # Set location for user1
    location1 = Location()
    location1.latitude = 1.01
    location1.longitude = 1.02
    profile1.location = location1

    # Set location for user2 (Close to user1, within 5km)
    location2 = Location()
    location2.latitude = 1.03
    location2.longitude = 1.04
    profile2.location = location2

    # Display user profiles
    print("---- User Profiles ----")
    app.display_user("user1")
    app.display_user("user2")

    # Find nearby users for user1 (within 5km)
    print("\n---- Nearby Users for user1 (within 5km) ----")
    nearby_users = app.find_nearby_users("user1", 5.0)
    print(f"Found {len(nearby_users)} nearby users")
    for user in nearby_users:
        print(f"- {user.profile.name} ({user.id})")

    # User1 swipes right on User2
    print("\n---- Swipe Actions ----")
    print("User1 swipes right on User2")
    app.swipe("user1", "user2", SwipeAction.RIGHT)

    # User2 swipes right on User1 (creating a match)
    print("User2 swipes right on User1")
    app.swipe("user2", "user1", SwipeAction.RIGHT)

    # Send messages in the chat room
    print("\n---- Chat Room ----")
    app.send_message("user1", "user2", "Hi Neha, Kaise ho?")

    app.send_message("user2", "user1", "Hi Rohan, Ma bdiya tum btao")

    # Display the chat room
    app.display_chat_room("user1", "user2")


if __name__ == "__main__":
    main()
