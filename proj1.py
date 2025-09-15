from abc import ABC, abstractmethod

class ABClass(ABC):
  def print(self, x):
    print("Passed value: ", x)

  
  @abstractmethod
  def display(self):
    print("We are inside ABClass method")

class testClass(ABClass):
  def display(self):
      print("We are inside test class display method")

test_obj = testClass()
test_obj.display()
test_obj.print(100)