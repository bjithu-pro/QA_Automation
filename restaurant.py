class Restaurat:
    def __init__(self, name, cuisine, rating):
        self.name = name
        self.cuisine = cuisine
        self.rating = rating
r1 = Restaurat("AHA", "Indian", 4.5)
r2 = Restaurat("Etlu", "Italian", 3.5)
print(r1.name)
print(r1.cuisine)
print(r1.rating)
print(r2.name)
print(r2.cuisine)
print(r2.rating)
    