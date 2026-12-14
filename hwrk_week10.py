from abc import ABC, abstractmethod

class Restaurant: #Static polymorphism
    def order(self, food=None, drink=None, takeaway=None):

        if food and drink and takeaway is not None:
            print(f"Ordered {food} with {drink}, takeaway: {takeaway}")

        elif food and drink:
            print(f"Ordered {food} with {drink}")

        elif food:
            print(f"Ordered {food}")

        elif drink:
            print(f"Ordered {food}")

        else:
            print("Invalid order")


restaurant = Restaurant()

restaurant.order("Burger")
restaurant.order("Pizza", "Water")
restaurant.order("Burger", "Water", True)

print("------------")
print("Bill:")

#Dynamic polymorphism
class Payment(ABC):
    def tip(self, amount):
        print(f"Tipped €{amount}")

    @abstractmethod
    def pay(self, amount):
        pass


class Cash(Payment):

    def pay(self, amount):
        print(f"Paying €{amount} in cash")


class Card(Payment):

    def pay(self, amount):
        print(f"Paying €{amount} by card")


class Online(Payment):

    def pay(self, amount):
        print(f"Transfered €{amount} ")


card = Card()
cash = Cash()
online = Online()

card.pay(25)
cash.pay(25)
online.pay(25)
card.tip(5)

