from models.Restaurant import Restaurant


# Singleton
class RestaurantManager:
    _instance: "RestaurantManager | None" = None

    # Treated as private: always use get_instance().
    def __init__(self):
        self.__restaurants: list[Restaurant] = []

    @classmethod
    def get_instance(cls) -> "RestaurantManager":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def add_restaurant(self, r: Restaurant) -> None:
        self.__restaurants.append(r)

    def search_by_location(self, loc: str) -> list[Restaurant]:
        result: list[Restaurant] = []
        loc = loc.lower()
        for r in self.__restaurants:
            rl = r.location.lower()
            if rl == loc:
                result.append(r)
        return result
