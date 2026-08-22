import pyttsx3
from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):

    def sound(self):
        return "Woof Woof"
t
class Cat(Animal):

    def sound(self):
        return "Meow Meow"


engine = pyttsx3.init()

dog = Dog()
cat = Cat()

engine.say(dog.sound())

engine.runAndWait()