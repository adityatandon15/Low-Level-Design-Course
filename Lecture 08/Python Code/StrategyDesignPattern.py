from abc import ABC, abstractmethod


# --- Strategy Interface for Walk ---
class WalkableRobot(ABC):

    @abstractmethod
    def walk(self) -> None:
        pass


# --- Concrete Strategies for walk ---
class NormalWalk(WalkableRobot):

    def walk(self) -> None:
        print("Walking normally...")


class NoWalk(WalkableRobot):

    def walk(self) -> None:
        print("Cannot walk.")


# --- Strategy Interface for Talk ---
class TalkableRobot(ABC):

    @abstractmethod
    def talk(self) -> None:
        pass


# --- Concrete Strategies for Talk ---
class NormalTalk(TalkableRobot):

    def talk(self) -> None:
        print("Talking normally...")


class NoTalk(TalkableRobot):

    def talk(self) -> None:
        print("Cannot talk.")


# --- Strategy Interface for Fly ---
class FlyableRobot(ABC):

    @abstractmethod
    def fly(self) -> None:
        pass


# --- Concrete Strategies for Fly ---
class NormalFly(FlyableRobot):

    def fly(self) -> None:
        print("Flying normally...")


class NoFly(FlyableRobot):

    def fly(self) -> None:
        print("Cannot fly.")


# --- Robot Base Class ---
class Robot(ABC):

    def __init__(self, w: WalkableRobot, t: TalkableRobot, f: FlyableRobot):
        self._walk_behavior = w
        self._talk_behavior = t
        self._fly_behavior = f

    def walk(self) -> None:
        self._walk_behavior.walk()

    def talk(self) -> None:
        self._talk_behavior.talk()

    def fly(self) -> None:
        self._fly_behavior.fly()

    # Abstract method for subclasses
    @abstractmethod
    def projection(self) -> None:
        pass


# --- Concrete Robot Types ---
class CompanionRobot(Robot):

    def __init__(self, w: WalkableRobot, t: TalkableRobot, f: FlyableRobot):
        super().__init__(w, t, f)

    def projection(self) -> None:
        print("Displaying friendly companion features...")


class WorkerRobot(Robot):

    def __init__(self, w: WalkableRobot, t: TalkableRobot, f: FlyableRobot):
        super().__init__(w, t, f)

    def projection(self) -> None:
        print("Displaying worker efficiency stats...")


# --- Main Function ---
def main():
    robot1: Robot = CompanionRobot(NormalWalk(), NormalTalk(), NoFly())
    robot1.walk()
    robot1.talk()
    robot1.fly()
    robot1.projection()

    print("--------------------")

    robot2: Robot = WorkerRobot(NoWalk(), NoTalk(), NormalFly())
    robot2.walk()
    robot2.talk()
    robot2.fly()
    robot2.projection()


if __name__ == "__main__":
    main()
