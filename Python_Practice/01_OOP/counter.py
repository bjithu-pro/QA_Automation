class Counter :
    def __init__(self):
        self.count = 0
    def increment(self):
        self.count = self.count + 1
        return self.count
c1 = Counter()
print(c1.increment())
print(c1.increment())
print(c1.increment())