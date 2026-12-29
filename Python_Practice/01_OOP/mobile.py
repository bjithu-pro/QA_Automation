class Mobile:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price
m1 = Mobile("MI","mi 10 Pro", 25000)
m2 = Mobile("APPLE", "I Phone 18 Pro", 100000)
print(m1.brand)
print(m1.model)
print(m1.price)
print(m2.brand)
print(m2.model)
print(m2.price)
