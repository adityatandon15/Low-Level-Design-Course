from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar("T")


# Python has its own iterator protocol (__iter__ / __next__), which for loops use.
# Here we build the pattern by hand to see how it works.
class Iterator(ABC, Generic[T]):

    @abstractmethod
    def has_next(self) -> bool:
        pass

    @abstractmethod
    def next(self) -> T:
        pass


class Iterable(ABC, Generic[T]):

    @abstractmethod
    def get_iterator(self) -> Iterator[T]:
        pass


# Linked List
class LinkedList(Iterable[int]):

    def __init__(self, value: int):
        self.data = value
        self.next: "LinkedList | None" = None

    def get_iterator(self) -> Iterator[int]:
        return LinkedListIterator(self)


# Binary Tree
class BinaryTree(Iterable[int]):

    def __init__(self, value: int):
        self.data = value
        self.left: "BinaryTree | None" = None
        self.right: "BinaryTree | None" = None

    def get_iterator(self) -> Iterator[int]:
        return BinaryTreeInorderIterator(self)


# Song and Playlist
class Song:

    def __init__(self, t: str, a: str):
        self.title = t
        self.artist = a


class Playlist(Iterable[Song]):

    def __init__(self):
        self.songs: list[Song] = []

    def add_song(self, s: Song) -> None:
        self.songs.append(s)

    def get_iterator(self) -> Iterator[Song]:
        return PlaylistIterator(self.songs)


# Concrete Iterators


class LinkedListIterator(Iterator[int]):

    def __init__(self, head: LinkedList):
        self.__current: LinkedList | None = head

    def has_next(self) -> bool:
        return self.__current is not None

    def next(self) -> int:
        val = self.__current.data
        self.__current = self.__current.next
        return val


class BinaryTreeInorderIterator(Iterator[int]):

    def __init__(self, root: BinaryTree):
        self.__stk: list[BinaryTree] = []
        self.__push_lefts(root)

    def __push_lefts(self, node: BinaryTree | None) -> None:
        while node is not None:
            self.__stk.append(node)
            node = node.left

    def has_next(self) -> bool:
        return len(self.__stk) > 0

    def next(self) -> int:
        node = self.__stk.pop()
        val = node.data
        if node.right is not None:
            self.__push_lefts(node.right)
        return val


class PlaylistIterator(Iterator[Song]):

    def __init__(self, v: list[Song]):
        self.__vec = v
        self.__index = 0

    def has_next(self) -> bool:
        return self.__index < len(self.__vec)

    def next(self) -> Song:
        song = self.__vec[self.__index]
        self.__index += 1
        return song


# Main Execution
def main():
    # ------------------------------------------------
    # LinkedList: 1 → 2 → 3
    linked_list = LinkedList(1)
    linked_list.next = LinkedList(2)
    linked_list.next.next = LinkedList(3)

    iterator1 = linked_list.get_iterator()

    print("LinkedList contents: ", end="")
    while iterator1.has_next():
        print(iterator1.next(), end=" ")
    print()

    # ------------------------------------------------

    # BinaryTree:
    #    2
    #   / \
    #  1   3
    root = BinaryTree(2)
    root.left = BinaryTree(1)
    root.right = BinaryTree(3)

    iterator2 = root.get_iterator()

    print("BinaryTree inorder: ", end="")
    while iterator2.has_next():
        print(iterator2.next(), end=" ")
    print()

    # ------------------------------------------------

    # Playlist
    playlist = Playlist()
    playlist.add_song(Song("Admirin You", "Karan Aujla"))
    playlist.add_song(Song("Husn", "Anuv Jain"))

    iterator3 = playlist.get_iterator()

    print("Playlist songs:")
    while iterator3.has_next():
        s = iterator3.next()
        print(f"  {s.title} by {s.artist}")


if __name__ == "__main__":
    main()
