from abc import ABC, abstractmethod


# ----------------------------
# Command Interface
# ----------------------------
class Command(ABC):

    @abstractmethod
    def execute(self) -> None:
        pass

    @abstractmethod
    def undo(self) -> None:
        pass


# ----------------------------
# Receivers
# ----------------------------
class Light:

    def on(self) -> None:
        print("Light is ON")

    def off(self) -> None:
        print("Light is OFF")


class Fan:

    def on(self) -> None:
        print("Fan is ON")

    def off(self) -> None:
        print("Fan is OFF")


# ----------------------------
# Concrete Command for Light
# ----------------------------
class LightCommand(Command):

    def __init__(self, l: Light):
        self.__light = l

    def execute(self) -> None:
        self.__light.on()

    def undo(self) -> None:
        self.__light.off()


# ----------------------------
# Concrete Command for Fan
# ----------------------------
class FanCommand(Command):

    def __init__(self, f: Fan):
        self.__fan = f

    def execute(self) -> None:
        self.__fan.on()

    def undo(self) -> None:
        self.__fan.off()


# ----------------------------
# Invoker: Remote Controller with a fixed list of 4 buttons
# ----------------------------
class RemoteController:
    __NUM_BUTTONS = 4

    def __init__(self):
        self.__buttons: list[Command | None] = [None] * self.__NUM_BUTTONS
        self.__button_pressed: list[bool] = [False] * self.__NUM_BUTTONS  # False = off, True = on

    def set_command(self, idx: int, cmd: Command) -> None:
        if 0 <= idx < self.__NUM_BUTTONS:
            self.__buttons[idx] = cmd
            self.__button_pressed[idx] = False

    def press_button(self, idx: int) -> None:
        if 0 <= idx < self.__NUM_BUTTONS and self.__buttons[idx] is not None:
            if not self.__button_pressed[idx]:
                self.__buttons[idx].execute()
            else:
                self.__buttons[idx].undo()
            self.__button_pressed[idx] = not self.__button_pressed[idx]
        else:
            print(f"No command assigned at button {idx}")


# ----------------------------
# Main Application
# ----------------------------
def main():
    living_room_light = Light()
    ceiling_fan = Fan()

    remote = RemoteController()

    remote.set_command(0, LightCommand(living_room_light))
    remote.set_command(1, FanCommand(ceiling_fan))

    # Simulate button presses (toggle behavior)
    print("--- Toggling Light Button 0 ---")
    remote.press_button(0)  # ON
    remote.press_button(0)  # OFF

    print("--- Toggling Fan Button 1 ---")
    remote.press_button(1)  # ON
    remote.press_button(1)  # OFF

    # Press unassigned button to show default message
    print("--- Pressing Unassigned Button 2 ---")
    remote.press_button(2)


if __name__ == "__main__":
    main()
