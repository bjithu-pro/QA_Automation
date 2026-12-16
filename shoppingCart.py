class shopping_cart:
    def __init__(self, product_name, price):
        self.product_name = product_name
        self.price = price
s1 = shopping_cart("mobile", 24500)
s2 = shopping_cart("mac", 240000)
print(s1.product_name)
print(s1.price)
print(s2.product_name)
print(s2.price)