from abc import ABC , abstractmethod

class Absclass(ABC):

    def print(self,x):
        print("Passed value:",x)

    @abstractmethod
    def task(self):
        pass

class test(Absclass):
    def task(self):
        print("We are inside test task")



testt = test()
testt.print(55)
testt.task()