# Parent Class
class Vehicle:
    def _init_(self, vehicle_number, driver_name):
        self.vehicle_number = vehicle_number
        self.driver_name = driver_name

# Bus inherits Vehicle
class Bus(Vehicle):
    def _init_(self, vehicle_number, driver_name, route, fare):
        super()._init_(vehicle_number, driver_name)
        self.route = route
        self.fare = fare

    def total_fare(self, passengers):
        return self.fare * passengers

# ChildBus inherits Bus (child gets 50% discount)
class ChildBus(Bus):
    def _init_(self, vehicle_number, driver_name, route, fare):
        super()._init_(vehicle_number, driver_name, route, fare)

    def total_child_fare(self, children):
        discount_fare = self.fare * 0.5   # 50% discount
        return discount_fare * children


# -----------------------------
# Example usage
# -----------------------------

# Normal Bus
bus1 = Bus("BD-4567", "Mr. Rahman", "Route 8", 40)

# Child Fare Bus
child_bus = ChildBus("BD-4567", "Mr. Rahman", "Route 8", 40)

# Passengers
adult_passengers = 5
child_passengers = 8

print("=== Bus Fare Calculation ===")
print("Adult Total Fare:", bus1.total_fare(adult_passengers))
print("Child Total Fare:", child_bus.total_child_fare(child_passengers))

# Grand total
grand_total = bus1.total_fare(adult_passengers) + child_bus.total_child_fare(child_passengers)
print("Grand Total Fare:", grand_total)