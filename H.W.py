
class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def display(self):
        print("Dog Name:", self.name)
        print("Breed:", self.breed)


d1 = Dog("Tommy", "Labrador")
d2 = Dog("Rocky", "German Shepherd")
d3 = Dog("Bruno", "Bulldog")
d4 = Dog("Max", "Pug")
d5 = Dog("Charlie", "Golden Retriever")

d1.display()
d2.display()
d3.display()
d4.display()
d5.display()




class Car:
    def __init__(self, name, brand, color, year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year

    def display(self):
        print("Car Name:", self.name)
        print("Brand:", self.brand)
        print("Color:", self.color)
        print("Year:", self.year)

        if self.year < 2000:
            print(self.name, "should go in scrap")


c1 = Car("Swift", "Maruti", "White", 1998)
c2 = Car("Fortuner", "Toyota", "Black", 2022)

c1.display()
print("----------------")
c2.display()

