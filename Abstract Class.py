from abc import ABC, abstractmethod
class Absclass(ABC):
    def print(self,x):
        print("The passed value is: ",x)
    @abstractmethod
    def task(self):
        print("We are inside Absclass class")
class test_class(Absclass):
    def task(self):
        print("We are inside test_class task!!")
a=test_class()
a.task()
a.print(100)