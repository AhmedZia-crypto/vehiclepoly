from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def DisplayType(self):
        pass
    def DisplayColor(self):
        print("Vehicles require fuel.")

class BMW(Vehicle):
    def Max_speed(s):
        print("280 km/h .")
    def Fuel_type(s):
        print("Petrol")

class Ferrari(Vehicle):
    def Max_speed(s):
        print("300 km/h.")
    def Fuel_type(s):
        print("Petrol")