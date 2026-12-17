class Bird:
    def __init__(self, name, species):
        self.name = name
        self.species = species
        print("Bird is Ready!")

    def whoisTHIS(self):
        print(f"Name:{self.name}, Species: {self.species}")

    def swim(self):
        print("Swim FASTER...")

class Penguin(Bird):
    def __init__(self, name, species):
        super().__init__(name, species)
        print("PENGUIN = READY!!!")
    def whoisTHIS(self):
        print(f"Penguin Name: {self.name}")
    def run(seld):
        print("RUN FASTER...")

peggy = Penguin("Peggy", "Emperor Penguin")
peggy.whoisTHIS()
peggy.swim()
peggy.run()
