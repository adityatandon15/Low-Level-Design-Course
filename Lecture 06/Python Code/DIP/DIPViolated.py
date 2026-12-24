# Low-level module
class MySQLDatabase:

    def save_to_sql(self, data: str) -> None:
        print(f"Executing SQL Query: INSERT INTO users VALUES('{data}');")


# Low-level module
class MongoDBDatabase:

    def save_to_mongo(self, data: str) -> None:
        print(f"Executing MongoDB Function: db.users.insert({{name: '{data}'}})")


# High-level module (Tightly coupled)
class UserService:

    def __init__(self):
        self.__sql_db = MySQLDatabase()
        self.__mongo_db = MongoDBDatabase()

    def store_user_to_sql(self, user: str) -> None:
        # MySQL-specific code
        self.__sql_db.save_to_sql(user)

    def store_user_to_mongo(self, user: str) -> None:
        # MongoDB-specific code
        self.__mongo_db.save_to_mongo(user)


# Main Execution
def main():
    service = UserService()
    service.store_user_to_sql("Aditya")
    service.store_user_to_mongo("Rohit")


if __name__ == "__main__":
    main()
