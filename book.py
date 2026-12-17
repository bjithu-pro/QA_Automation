class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price
b1 = Book("long life", "sai",500)
b2 = Book("once in a life", "jithendra",800)
print(b1.title)
print(b1.author)
print(b1.price)
print(b2.title)
print(b2.author)
print(b2.price)

