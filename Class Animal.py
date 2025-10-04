from abc import ABC, abstractmethod
class Animal(ABC):
    def move(self):
        pass
class Human(Animal):
    def move(self):
        print("Hi!! This is human! I can walk,run and speak!")
class Dog(Animal):
    def move(self):
        print("Hi!! This is Dog! I can bark!")
class Snake(Animal):
    def move(self):
        print("Hi!! This is Snake! I can crawl!")
class Lion(Animal):
    def move(self):
        print("I can roar!")
r=Human()
r.move()
a=Dog()
a.move()
b=Snake()
b.move()
c=Lion()
c.move()