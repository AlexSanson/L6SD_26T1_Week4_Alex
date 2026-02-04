"""Week 4 Day 2, 3 and 4 exercises."""

# Singleton pattern
class PresidentSignature:
    _instance = None
    _president = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(PresidentSignature, cls).__new__(cls)
            cls._president = "Joe Biden"
        return cls._instance
    
    def get_signature(self):
        return f"Signature of {self._president}"

sign = PresidentSignature()
print(sign.get_signature())

print()
# Factory pattern
class Car:
    def install(self):
        pass
class Engine1(Car):
    def install(self):
        return "Type 1 Engine installed"
class Engine2(Car):
    def install(self):
        return "Type 2 Engine installed"
class Engine3(Car):
    def install(self):
        return "Type 3 Engine installed"
class CarFactory:
    def create_car(self, model):
        if model == "Type 1":
            return Engine1()
        elif model == "Type 2":
            return Engine2()
        elif model == "Type 3":
            return Engine3()
        else:
            raise ValueError("Unknown car model")
        
factory = CarFactory()
car1 = factory.create_car("Type 1")
car2 = factory.create_car("Type 2")
car3 = factory.create_car("Type 3")
cars = [car1, car2, car3]
for car in cars:
    print(car.install())

print()
# Prototype pattern
import copy

class DrawingPrototype:
    def clone(self):
        pass

class Circle(DrawingPrototype):
    def clone(self):
        return copy.copy(self)

class Rectangle(DrawingPrototype):
    def clone(self):
        return copy.copy(self)
    
circle1 = Circle()
rectangle = Rectangle()

shapes = []

for _ in range(6):
    shapes.append(circle1.clone())

for _ in range(4):
    shapes.append(rectangle.clone())

for idx, shape in enumerate(shapes):
    print(f"Shape {idx + 1}: {type(shape).__name__}")

print()
# Counter singleton
class Counter:
    _instance = None
    _count = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Counter, cls).__new__(cls)
            cls._count = 0
        return cls._instance
    
    def increase(self):
        self._count += 1
        return self._count
    
    def decrease(self):
        self._count -= 1
        return self._count
    
    def reset(self):
        self._count = 0
        return self._count
    
counter = Counter()
print(counter.increase())
print(counter.increase())
counter2 = Counter()
print(counter2.increase())
print(counter2.reset())

print()
# Greeting card factory
class GreetingCard:
    def create_card(self):
        pass
class BirthdayCard(GreetingCard):
    def create_card(self):
        return "Happy Birthday!"
class NewYearCard(GreetingCard):
    def create_card(self):
        return "Happy New Year!"
class ChristmasCard(GreetingCard):
    def create_card(self):
        return "Merry Christmas!"
class GreetingCardFactory:
    def create_card(self, occasion):
        if occasion == "Birthday":
            return BirthdayCard()
        elif occasion == "Christmas":
            return ChristmasCard()
        elif occasion == "New Year":
            return NewYearCard()
        else:
            raise ValueError("Unknown occasion")

factory = GreetingCardFactory()
card1 = factory.create_card("Birthday")
card2 = factory.create_card("Christmas")
card3 = factory.create_card("New Year")
cards = [card1, card2, card3]
for card in cards:
    print(card.create_card())