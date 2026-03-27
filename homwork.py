class vehicle:
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

class bus(vehicle):
    def __init__(self, name, max_speed, mileage, capacity):
        super().__init__(name, max_speed, mileage)
        self.capacity = capacity


def  price(bus):
    if bus.capacity > 50:
        return 1000
    else:
        return 500

bus1 = bus("bus", 180, 14500, 50)
print(price(bus1))

