def fibonacci(n):
    a = 0
    b = 1

    while a <= n:
        yield a
        a, b = b, a + b


n = int(input("Enter the limit: "))
print("task2")
for num in fibonacci(n):
    print(num)
    
    
#task3
class EvenNumbers:
    def __init__(self):
        self.num = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.num <= 100:
            value = self.num
            self.num += 2
            return value
        else:
            raise StopIteration


numbers = EvenNumbers()
print("task3")
for num in numbers:
    print(num)
    
#task4
    
class ReverseIterator:
    def __init__(self, items):
        self.items = items
        self.index = len(items) - 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= 0:
            value = self.items[self.index]
            self.index -= 1
            return value
        else:
            raise StopIteration


my_list = [10, 20, 30, 40, 50]

reverse = ReverseIterator(my_list)
print("task4")
for item in reverse:
    print(item)
    
    
#Task5
class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def __iter__(self):
        return ShoppingCartIterator(self.items)


class ShoppingCartIterator:
    def __init__(self, items):
        self.items = items
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.items):
            item = self.items[self.index]
            self.index += 1
            return item
        else:
            raise StopIteration


cart = ShoppingCart()
print("Task5")
cart.add_item("Laptop")
cart.add_item("Mouse")
cart.add_item("Keyboard")
cart.add_item("Monitor")

for item in cart:
    print(item)