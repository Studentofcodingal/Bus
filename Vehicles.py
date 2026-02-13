class Vehicle:
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage
class bus(Vehicle):
    pass
School_bus = bus("School Volvo", 215, 18)
print(f"Bus's name : - {School_bus.name}, Bus's max speed : - {School_bus.max_speed}, Bus's mileage : - {School_bus.mileage}")