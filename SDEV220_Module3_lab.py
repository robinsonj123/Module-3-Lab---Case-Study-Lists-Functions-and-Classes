# Program Name: vehicle_app.py
# Author: JaCoi Robinson
# Date Last Updated: 11/17/2025
# Purpose: This program accepts input from the user for an automobile, 
# stores information in a vehicle superclass and automobile subclass and
# prints the details
# Variables:
#   vehicle_type: stores the type of vehicle (car, truck, etc.)
#   year: stores the year of the automobile
#   make: stores the make of the automobile
#   model: stores the model of the automobile
#   doors: stores number of doors 
#   roof: stores type of roof 


# Superclass
class Vehicle:
    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type


# Subclass
class Automobile(Vehicle):
    def __init__(self, year, make, model, doors, roof):
        super().__init__("car")  # Vehicle type is always "car" for this assignment
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof


# Main program
def main():
    print("Welcome! Please enter your car details.")

    year = input("Enter the year: ")
    make = input("Enter the make: ")
    model = input("Enter the model: ")
    doors = input("Enter number of doors (2 or 4): ")
    roof = input("Enter type of roof (solid or sun roof): ")

    car = Automobile(year, make, model, doors, roof)

    print("\nVehicle Details:")
    print(f"Vehicle type: {car.vehicle_type}")
    print(f"Year: {car.year}")
    print(f"Make: {car.make}")
    print(f"Model: {car.model}")
    print(f"Number of doors: {car.doors}")
    print(f"Type of roof: {car.roof}")


if __name__ == "__main__":
    main()
