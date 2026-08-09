# Vehicle Rental Management System



class Vehicle:
    def __init__(self, vehicle_id, vehicle_name, vehicle_type, rent_per_day):
        self.vehicle_id = vehicle_id
        self.vehicle_name = vehicle_name
        self.vehicle_type = vehicle_type
        self.rent_per_day = rent_per_day
        self.is_available = True

    def display_vehicle(self):
        status = "Available" if self.is_available else "Rented"

        print(
            f"ID: {self.vehicle_id} | "
            f"Name: {self.vehicle_name} | "
            f"Type: {self.vehicle_type} | "
            f"Rent/Day: ₹{self.rent_per_day} | "
            f"Status: {status}"
        )


class Rental:
    def __init__(self, rental_id, customer_name, vehicle, days):
        self.rental_id = rental_id
        self.customer_name = customer_name
        self.vehicle = vehicle
        self.days = days
        self.total_charge = self.calculate_charges()

    def calculate_charges(self):
        return self.vehicle.rent_per_day * self.days

    def display_rental(self):
        print("\n----- Rental Details -----")
        print("Rental ID:", self.rental_id)
        print("Customer Name:", self.customer_name)
        print("Vehicle:", self.vehicle.vehicle_name)
        print("Number of Days:", self.days)
        print("Total Charge: ₹", self.total_charge)


class VehicleRentalSystem:
    def __init__(self):
        self.vehicles = []
        self.rentals = []
        self.vehicle_counter = 1
        self.rental_counter = 1

    # Add a new vehicle
    def add_vehicle(self):
        print("\n----- Add Vehicle -----")

        name = input("Enter vehicle name: ")
        vehicle_type = input("Enter vehicle type (Car/Bike/Van): ")

        try:
            rent = float(input("Enter rent per day: "))
        except ValueError:
            print("Invalid rent amount!")
            return

        vehicle = Vehicle(
            self.vehicle_counter,
            name,
            vehicle_type,
            rent
        )

        self.vehicles.append(vehicle)
        self.vehicle_counter += 1

        print("Vehicle added successfully!")

    # Display all vehicles
    def display_vehicles(self):
        print("\n----- Vehicle List -----")

        if not self.vehicles:
            print("No vehicles available.")
            return

        for vehicle in self.vehicles:
            vehicle.display_vehicle()

    # Find vehicle by ID
    def find_vehicle(self, vehicle_id):
        for vehicle in self.vehicles:
            if vehicle.vehicle_id == vehicle_id:
                return vehicle

        return None

    # Rent a vehicle
    def rent_vehicle(self):
        print("\n----- Rent Vehicle -----")

        self.display_vehicles()

        try:
            vehicle_id = int(input("\nEnter vehicle ID to rent: "))
        except ValueError:
            print("Invalid vehicle ID!")
            return

        vehicle = self.find_vehicle(vehicle_id)

        if vehicle is None:
            print("Vehicle not found!")
            return

        if not vehicle.is_available:
            print("Sorry, this vehicle is already rented.")
            return

        customer_name = input("Enter customer name: ")

        try:
            days = int(input("Enter number of rental days: "))

            if days <= 0:
                print("Number of days must be greater than 0.")
                return

        except ValueError:
            print("Invalid number of days!")
            return

        rental = Rental(
            self.rental_counter,
            customer_name,
            vehicle,
            days
        )

        vehicle.is_available = False

        self.rentals.append(rental)
        self.rental_counter += 1

        print("\nVehicle rented successfully!")
        rental.display_rental()

    # Return a vehicle
    def return_vehicle(self):
        print("\n----- Return Vehicle -----")

        try:
            vehicle_id = int(input("Enter vehicle ID to return: "))
        except ValueError:
            print("Invalid vehicle ID!")
            return

        vehicle = self.find_vehicle(vehicle_id)

        if vehicle is None:
            print("Vehicle not found!")
            return

        if vehicle.is_available:
            print("This vehicle is already available.")
            return

        vehicle.is_available = True

        print("Vehicle returned successfully!")

    # Display all rental records
    def display_rentals(self):
        print("\n----- Rental Records -----")

        if not self.rentals:
            print("No rental records found.")
            return

        for rental in self.rentals:
            rental.display_rental()


# Main Program
def main():

    system = VehicleRentalSystem()

    while True:

        print("\n======= Vehicle Rental Management System =======")
        print("1. Add Vehicle")
        print("2. Display Vehicles")
        print("3. Rent Vehicle")
        print("4. Return Vehicle")
        print("5. Display Rental Records")
        print("6. Exit")
        

        choice = input("Enter your choice: ")

        if choice == "1":
            system.add_vehicle()

        elif choice == "2":
            system.display_vehicles()

        elif choice == "3":
            system.rent_vehicle()

        elif choice == "4":
            system.return_vehicle()

        elif choice == "5":
            system.display_rentals()

        elif choice == "6":
            print("Thank you for using Vehicle Rental Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


# Program starts here
if __name__ == "__main__":
    main()