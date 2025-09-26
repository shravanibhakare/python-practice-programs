"""
class Vehicle:
	def __init__(self, name):
		self.name = name
		
class Car(Vehicle):
	def __init__(self, name, average):
		super().__init__(self,name)
		self.average = average
		
car = Car('roolsroyece',345)
print(car.name)
print(car.average)"""
class Person:
    def __init__(self, name="Unknown", age=0):
        self.name = name
        self.age = age 

person1 = Person("John", 25)
person2 = Person("Alice")
print(person1.name, person1.age)  # Output: John 25
print(person2.name, person2.age)  # Output: Alice 0

