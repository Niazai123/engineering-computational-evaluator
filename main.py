import math as m

G = 9.81

def validate_inputs(*values):
    converted_values = []
    for value in values:
        try:
            converted_value = float(value)
        except (ValueError, TypeError):
            raise ValueError("Invalid input. Please enter numerical values.") from None
        if not m.isfinite(converted_value):
            raise ValueError("Input must be finite numbers.")
        converted_values.append(converted_value)
    return tuple(converted_values)

def calculate_speed(distance, time):
    
    distance, time = validate_inputs(distance, time)
    if time <= 0:
        raise ValueError("Time must be greater than zero.")
    if distance < 0:
        raise ValueError("Distance cannot be negative.")
    speed = distance/time
    if not m.isfinite(speed):
        raise ValueError("Calculation is outside the numerical range.")
    return speed
    


def calculate_acceleration(initial_velocity, final_velocity, time):
        
    initial_velocity, final_velocity, time = validate_inputs(initial_velocity, final_velocity, time) 
    if time <= 0:
        raise ValueError("Time must be greater than zero.")
    acceleration = (final_velocity - initial_velocity)/time
    if not m.isfinite(acceleration):
        raise ValueError("Calculation is outside the numerical range.")
    return acceleration
    

def calculate_kinetic_energy(mass, velocity):
    
    mass, velocity = validate_inputs(mass, velocity)
    if mass <= 0:
            raise ValueError("Mass must be greater than zero.")
    try:
        kinetic_energy = 0.5*mass*velocity**2
    except OverflowError:
        raise ValueError("Calculation is outside the numerical range.") from None
    if not m.isfinite(kinetic_energy):
        raise ValueError("Calculation is outside the numerical range.")
    return kinetic_energy
    

def calculate_potential_energy(mass, height):
    
    mass, height = validate_inputs(mass, height)
    if mass <= 0:
        raise ValueError("Mass must be greater than zero.")
    potential_energy = mass*G*height
    if not m.isfinite(potential_energy):
        raise ValueError("Calculation is outside the numerical range.")
    return potential_energy
    

def display_result(result):
    print(result)
    input("\nPress enter to continue...")


def handle_calculation(choice):
    if choice == 1:
        print("You selected Average speed.")
        distance = input("Enter distance in meters: ")
        time = input("Enter time in seconds:")
        result = calculate_speed(distance, time)
        display_result(f"Average speed:{result:.2f} m/s")
    elif choice == 2:
        print("You selected Acceleration.")
        initial_velocity = input("Enter initial velocity in m/s:")
        final_velocity = input("Enter final velocity in m/s:")
        time = input("Enter time in seconds: ")
        result = calculate_acceleration(initial_velocity, final_velocity, time)
        display_result(f"Average acceleration:{result:.2f} m/s\u00b2")
    elif choice == 3:
        print("You selected Kinetic Energy.")
        mass = input("Enter mass in kg: ")
        velocity = input("Enter velocity in m/s:")
        result = calculate_kinetic_energy(mass, velocity)
        display_result(f"Kinetic energy:{result:.2f} J")
    elif choice == 4:
        print("You selected Potential Energy.")
        mass = input("Enter mass in kg: ")
        height = input("Enter height in meters: ")
        result = calculate_potential_energy(mass, height)
        display_result(f"Potential energy:{result:.2f} J")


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
 
            choice = int(input("Enter your choice (1-5):"))
        except ValueError:
            print("Invalid input. Choice must be an integer (1-5)")
            continue
    
        if choice == 5:
            print("Exiting...")
        elif choice in (1,2,3,4):
            handle_calculation(choice)
        else:
            print("Invalid input. Please enter the number 1-5.")


if __name__ == "__main__":
    main()

 