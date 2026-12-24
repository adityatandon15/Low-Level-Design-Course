from abc import ABC, abstractmethod


class IDocumentReader(ABC):

    @abstractmethod
    def unlock_pdf(self, file_path: str, password: str) -> None:
        pass


class RealDocumentReader(IDocumentReader):

    def unlock_pdf(self, file_path: str, password: str) -> None:
        print(f"[RealDocumentReader] Unlocking PDF at: {file_path}")
        print(f"[RealDocumentReader] PDF unlocked successfully with password: {password}")
        print("[RealDocumentReader] Displaying PDF content...")


class User:

    def __init__(self, name: str, is_premium: bool):
        self.name = name
        self.premium_membership = is_premium


# Protection proxy
class DocumentProxy(IDocumentReader):

    def __init__(self, user: User):
        self.__real_reader = RealDocumentReader()
        self.__user = user

    def unlock_pdf(self, file_path: str, password: str) -> None:
        if not self.__user.premium_membership:
            print("[DocumentProxy] Access denied. Only premium members can unlock PDFs.")
            return
        self.__real_reader.unlock_pdf(file_path, password)


# Main Execution
def main():
    user1 = User("Rohan", False)
    user2 = User("Rashmi", True)

    print("== Rohan (Non-Premium) tries to unlock PDF ==")
    doc_reader: IDocumentReader = DocumentProxy(user1)
    doc_reader.unlock_pdf("protected_document.pdf", "secret123")

    print("\n== Rashmi (Premium) unlocks PDF ==")
    doc_reader = DocumentProxy(user2)
    doc_reader.unlock_pdf("protected_document.pdf", "secret123")


if __name__ == "__main__":
    main()
