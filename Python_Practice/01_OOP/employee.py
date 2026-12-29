class Employee :
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def increase_salary(self, amount):
        self.salary = self.salary + amount
        return self.salary
s1 = Employee("jithendra", 45000)
print(s1.increase_salary(10000))
print(s1.increase_salary(10000))

        

