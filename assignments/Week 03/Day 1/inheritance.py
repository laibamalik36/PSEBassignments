# Inheritance: Cat reuses Animal features and adds its own behavior
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
        self.is_full = False

    def eat(self, food):
        if not food or not food.strip():
            print(f"[{self.name}] Please provide a valid food item.")
            return

        self.is_full = True
        print(f"[{self.name}] ({self.species}) is eating {food.strip()}.")

    def sleep(self):
        print(f"[{self.name}] is sleeping peacefully.")


class Cat(Animal):
    def __init__(self, name, indoor=True):
        super().__init__(name, species="Cat")
        self.indoor = indoor

    def meow(self):
        status = "hungry" if not self.is_full else "content"
        print(f"[{self.name}] says: Meow! (currently {status})")

    def show_info(self):
        living_type = "Indoor" if self.indoor else "Outdoor"
        print("\n=== Cat Profile ===")
        print(f"Name    : {self.name}")
        print(f"Species : {self.species}")
        print(f"Habitat : {living_type}")
        print(f"Full    : {self.is_full}")


my_cat = Cat("Whiskers", indoor=True)
my_cat.show_info()
my_cat.meow()
my_cat.eat("salmon")
my_cat.meow()
my_cat.sleep()