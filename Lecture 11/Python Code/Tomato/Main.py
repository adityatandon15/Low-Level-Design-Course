from models.User import User
from strategies.UpiPaymentStrategy import UpiPaymentStrategy
from TomatoApp import TomatoApp


# Main Execution
def main():
    # Simulating a happy flow
    # Create TomatoApp Object
    tomato = TomatoApp()

    # Simulate a user coming in (Happy Flow)
    user = User(101, "Aditya", "Delhi")
    print(f"User: {user.name} is active.")

    # User searches for restaurants by location
    restaurant_list = tomato.search_restaurants("Delhi")

    if not restaurant_list:
        print("No restaurants found!")
        return

    print("Found Restaurants:")
    for restaurant in restaurant_list:
        print(f" - {restaurant.name}")

    # User selects a restaurant
    tomato.select_restaurant(user, restaurant_list[0])
    print(f"Selected restaurant: {restaurant_list[0].name}")

    # User adds items to the cart
    tomato.add_to_cart(user, "P1")
    tomato.add_to_cart(user, "P2")

    tomato.print_user_cart(user)

    # User checkout the cart
    order = tomato.checkout_now(user, "Delivery", UpiPaymentStrategy("1234567890"))

    # User pays for the cart. If payment is successful, notification is sent.
    tomato.pay_for_order(user, order)


if __name__ == "__main__":
    main()
