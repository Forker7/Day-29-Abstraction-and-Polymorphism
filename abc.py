from abc import ABC , abstractmethod

class Animal(ABC):
    @abstractmethod
    def move(self):
        pass


class Human(Animal):
    def move(self):
        print("I can walk and run.")

class Dog(Animal):
    def move(self):
        print("I can walk and run too.")

class Shark(Animal):
    def move(self):
        print("I can swim.")

class Dragon(Animal):
    def move(self):
        print("I can fly.")

class Snake(Animal):
    def move(self):
        print("I can Slide.")


H = Human()
H.move()

D = Dog()
D.move()
    

S = Shark()
S.move()

D = Dragon()
D.move()

SN = Snake()
SN.move()

