# Memento - Stores database state snapshot
class DatabaseMemento:

    def __init__(self, db_data: dict[str, str]):
        self.__data = dict(db_data)  # copy, so later changes don't affect the snapshot

    @property
    def state(self) -> dict[str, str]:
        return self.__data


# Originator - The database whose state we want to save/restore
class Database:

    def __init__(self):
        self.__records: dict[str, str] = {}

    # Insert a record
    def insert(self, key: str, value: str) -> None:
        self.__records[key] = value
        print(f"Inserted: {key} = {value}")

    # Update a record
    def update(self, key: str, value: str) -> None:
        if key in self.__records:
            self.__records[key] = value
            print(f"Updated: {key} = {value}")
        else:
            print(f"Key not found for update: {key}")

    # Delete a record
    def remove(self, key: str) -> None:
        if key in self.__records:
            del self.__records[key]
            print(f"Deleted: {key}")
        else:
            print(f"Key not found for deletion: {key}")

    # Create memento - Save current state
    def create_memento(self) -> DatabaseMemento:
        print("Creating database backup...")
        return DatabaseMemento(self.__records)

    # Restore from memento - Rollback to saved state
    def restore_from_memento(self, memento: DatabaseMemento) -> None:
        self.__records = dict(memento.state)
        print("Database restored from backup!")

    # Display current database state
    def display_records(self) -> None:
        print("\n--- Current Database State ---")
        if not self.__records:
            print("Database is empty")
        else:
            for key, value in self.__records.items():
                print(f"{key} = {value}")
        print("-----------------------------\n")


# Caretaker - Manages the memento (transaction manager)
class TransactionManager:

    def __init__(self):
        self.__backup: DatabaseMemento | None = None

    # Begin transaction - create backup
    def begin_transaction(self, db: Database) -> None:
        print("=== BEGIN TRANSACTION ===")
        self.__backup = db.create_memento()

    # Commit transaction - discard backup
    def commit_transaction(self) -> None:
        print("=== COMMIT TRANSACTION ===")
        self.__backup = None
        print("Transaction committed successfully!")

    # Rollback transaction - restore from backup
    def rollback_transaction(self, db: Database) -> None:
        print("=== ROLLBACK TRANSACTION ===")
        if self.__backup is not None:
            db.restore_from_memento(self.__backup)
            self.__backup = None
            print("Transaction rolled back!")
        else:
            print("No backup available for rollback!")


# Main Execution
def main():
    db = Database()
    tx_manager = TransactionManager()

    # success scenario
    tx_manager.begin_transaction(db)
    db.insert("user1", "Aditya")
    db.insert("user2", "Rohit")
    tx_manager.commit_transaction()

    db.display_records()

    # Failed scenario
    tx_manager.begin_transaction(db)
    db.insert("user3", "Saurav")
    db.insert("user4", "Manish")

    db.display_records()

    # Some error -> Rollback
    print("ERROR: Something went wrong during transaction!")
    tx_manager.rollback_transaction(db)

    db.display_records()


if __name__ == "__main__":
    main()
