from Facade import SantaClausFacade
from Command import GiftOrderCommand
from Delivery import ReindeerDelivery, DroneDelivery, SleighDelivery

if __name__ == "__main__":
    print("LA FABRIQUE DU PÈRE NOËL")

    santa = SantaClausFacade()
    order = GiftOrderCommand(santa)

    print("Commande 1")
    order.execute(gift_type="toy", strategy = ReindeerDelivery())

    print("Commande 2")
    order.execute(gift_type="videogame", strategy = DroneDelivery())

    print("Commande 3")
    order.execute(gift_type="book", strategy = SleighDelivery())
