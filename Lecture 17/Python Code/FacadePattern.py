# Subsystems
class PowerSupply:

    def provide_power(self) -> None:
        print("Power Supply: Providing power...")


class CoolingSystem:

    def start_fans(self) -> None:
        print("Cooling System: Fans started...")


class CPU:

    def initialize(self) -> None:
        print("CPU: Initialization started...")


class Memory:

    def self_test(self) -> None:
        print("Memory: Self-test passed...")


class HardDrive:

    def spin_up(self) -> None:
        print("Hard Drive: Spinning up...")


class BIOS:

    def boot(self, cpu: CPU, memory: Memory) -> None:
        print("BIOS: Booting CPU and Memory checks...")
        cpu.initialize()
        memory.self_test()


class OperatingSystem:

    def load(self) -> None:
        print("Operating System: Loading into memory...")


# Facade
class ComputerFacade:

    def __init__(self):
        self.__power_supply = PowerSupply()
        self.__cooling_system = CoolingSystem()
        self.__cpu = CPU()
        self.__memory = Memory()
        self.__hard_drive = HardDrive()
        self.__bios = BIOS()
        self.__os = OperatingSystem()

    def start_computer(self) -> None:
        print("----- Starting Computer -----")
        self.__power_supply.provide_power()
        self.__cooling_system.start_fans()
        self.__bios.boot(self.__cpu, self.__memory)
        self.__hard_drive.spin_up()
        self.__os.load()
        print("Computer Booted Successfully!")


# Client
def main():
    computer = ComputerFacade()
    computer.start_computer()


if __name__ == "__main__":
    main()
