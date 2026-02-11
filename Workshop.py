class Lutin:
    def __init__(self, name):
        self.name = name

    def update(self, gift_description):
        print(f"Elf {self.name} notified: {gift_description}")

class Workshop:
    def __init__(self):
        self.observers = []

    def register(self, observer):
        self.observers.append(observer)

    def notify(self, gift_description):
        for observer in self.observers:
            observer.update(gift_description)
