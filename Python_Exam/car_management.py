class Car:
    def __init__(self, brand, model, year, mileage):
        self.brand = brand
        self.model = model
        self.year = year
        self.mileage = mileage
        self.service_history = []

    def add_service(self, current_mileage):
        if len(self.service_history) == 0:
            self.service_history.append(current_mileage)
            print("Service recorded for " + self.brand + " " + self.model + " at " + str(current_mileage) + " km.")
        else:
            last_service = self.service_history[-1]
            if current_mileage > last_service:
                self.service_history.append(current_mileage)
                print("Service recorded for " + self.brand + " " + self.model + " at " + str(current_mileage) + " km.")
            else:
                print("Invalid mileage: current mileage must be greater than the last recorded service mileage.")

    def needs_service(self):
        if len(self.service_history) == 0:
            return True
        last_service = self.service_history[-1]
        if self.mileage - last_service > 10000:
            return True
        return False

    def __str__(self):
        return "Brand: " + self.brand + ", Model: " + self.model + ", Year: " + str(self.year) + ", Mileage: " + str(self.mileage) + " km"

    def __eq__(self, other):
        if not isinstance(other, Car):
            return False
        return self.brand == other.brand and self.model == other.model


car1 = Car("Toyota", "Corolla", 2018, 85000)
car2 = Car("Honda", "Civic", 2020, 25000)
car3 = Car("Toyota", "Corolla", 2022, 15000)

print("Car 1:", car1)
print("Car 2:", car2)
print("Car 3:", car3)

print("Registering services for car1...")
car1.add_service(50000)
car1.add_service(65000)
car1.add_service(70000)
car1.add_service(60000)

print("Registering services for car2...")
car2.add_service(20000)

print("Registering services for car3...")
car3.add_service(5000)

print("Is car1 equal to car2?", car1 == car2)
print("Is car1 equal to car3?", car1 == car3)

print("Does car1 need service?", car1.needs_service())
print("Does car2 need service?", car2.needs_service())
print("Does car3 need service?", car3.needs_service())