from physics import(
    calculate_speed,
    calculate_acceleration,
    calculate_kinetic_energy,
    calculate_potential_energy
)


def display_result(result):
    print(result)
    input("\nPress enter to continue...")


def handle_calculation(choice):
    if choice == 1:
        print("You selected Average speed.")
        distance = input("Enter distance in meters: ")
        time = input("Enter time in seconds:")
        try:
            result = calculate_speed(distance, time)
            display_result(f"Average speed: {result:.2f} m/s")
        except ValueError as e:
            display_result(f"Error: {e}")
    elif choice == 2:
        print("You selected Acceleration.")
        initial_velocity = input("Enter initial velocity in m/s: ")
        final_velocity = input("Enter final velocity in m/s: ")
        time = input("Enter time in seconds: ")
        try:
            result = calculate_acceleration(initial_velocity, final_velocity, time)
            display_result(f"Average acceleration: {result:.2f} m/s\u00b2")
        except ValueError as e:
            display_result(f"Error: {e}")
    elif choice == 3:
        print("You selected Kinetic Energy.")
        mass = input("Enter mass in kg: ")
        velocity = input("Enter velocity in m/s: ")
        try:
            result = calculate_kinetic_energy(mass, velocity)
            display_result(f"Kinetic energy: {result:.2f} J")
        except ValueError as e:
            display_result(f"Error: {e}")
    elif choice == 4:
        print("You selected Potential Energy.")
        mass = input("Enter mass in kg: ")
        height = input("Enter height in meters: ")
        try:
            result = calculate_potential_energy(mass, height)
            display_result(f"Potential energy: {result:.2f} J")
        except ValueError as e:
            display_result(f"Error: {e}")

def main():
    choice = 0
    while choice != 5: 
        try:
            print("==================================")
            print("          Physics Toolkit")  
            print("==================================")
            print("1. Calculate Average Speed")
            print("2. Calculate Acceleration")
            print("3. Calculate Kinetic Energy")
            print("4. Calculate Potential Energy")
            print("5. Exit")
 
            choice = int(input("Enter your choice (1-5): "))
        except ValueError:
            print("Invalid input. Choice must be an integer (1-5)")
            continue
    
        if choice == 5:
            print("Exiting...")
        elif choice in (1,2,3,4):
            handle_calculation(choice)
        else:
            print("Invalid input. Please enter the number 1-5.")