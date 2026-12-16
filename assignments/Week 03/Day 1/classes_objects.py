# Vehicle class solving a practical fuel and trip check problem
class Vehicle:
    def __init__(self, brand, fuel_liters, mileage_km_per_l):
        self.brand = brand
        self.fuel_liters = fuel_liters
        self.mileage_km_per_l = mileage_km_per_l

    def max_range_km(self):
        return self.fuel_liters * self.mileage_km_per_l

    def refuel(self, liters):
        if liters <= 0:
            print(f"[{self.brand}] Refuel amount must be greater than 0.")
            return
        self.fuel_liters += liters
        print(f"[{self.brand}] Added {liters} L. Current fuel: {self.fuel_liters:.2f} L")

    def drive(self, distance_km):
        if distance_km <= 0:
            print(f"[{self.brand}] Distance must be greater than 0 km.")
            return

        fuel_needed = distance_km / self.mileage_km_per_l
        if fuel_needed > self.fuel_liters:
            print(
                f"[{self.brand}] Not enough fuel for {distance_km} km "
                f"(Need {fuel_needed:.2f} L, have {self.fuel_liters:.2f} L)."
            )
            return

        self.fuel_liters -= fuel_needed
        print(
            f"[{self.brand}] Completed {distance_km} km trip "
            f"(Used {fuel_needed:.2f} L, remaining: {self.fuel_liters:.2f} L)."
        )

    def show_status(self):
        print(f"\n=== {self.brand} Status ===")
        print(f"Fuel Left : {self.fuel_liters:.2f} L")
        print(f"Mileage   : {self.mileage_km_per_l} km/L")
        print(f"Max Range : {self.max_range_km():.2f} km")


# Creating objects (instances) of Vehicle
bike = Vehicle("Honda CD 70", fuel_liters=3.0, mileage_km_per_l=50)
car = Vehicle("Toyota Corolla", fuel_liters=10.0, mileage_km_per_l=14)

bike.show_status()
bike.drive(120)
bike.drive(80)      # Insufficient fuel check
bike.refuel(2.0)
bike.drive(80)

car.show_status()
car.drive(110)