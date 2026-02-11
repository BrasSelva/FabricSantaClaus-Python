class Toy:
    def description(self):
        return "Toy"

class Book:
    def description(self):
        return "Book"

class VideoGame:
    def description(self):
        return "Video Game"

class GiftFactory:
    @staticmethod
    def create_gift(gift_type):
        if gift_type == "toy":
            return Toy()
        elif gift_type == "book":
            return Book()
        elif gift_type == "videogame":
            return VideoGame()
        else:
            raise ValueError("Unknown gift type")
