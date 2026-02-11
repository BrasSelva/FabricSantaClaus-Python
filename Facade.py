from Gifts import GiftFactory
from Decorators import GiftWrap, Ribbon, Notifier
from Workshop import Workshop, Lutin

class SantaClausFacade:
    def __init__(self):
        self.factory = GiftFactory()
        self.workshop = Workshop()
        self.workshop.register(Lutin("Dylan"))
        self.workshop.register(Lutin("Matteo"))

    def prepare_and_deliver_gift(self, gift_type, delivery_strategy):
        gift = self.factory.create_gift(gift_type)
        gift = GiftWrap(gift)
        gift = Ribbon(gift)
        gift = Notifier(gift, "Mouhahaha!")

        final_description = gift.description()

        self.workshop.notify(final_description)

        print(f"PRODUCT: {final_description}")
        print(f"LOGISTICS: {delivery_strategy.deliver()}")
        print("-" * 30)