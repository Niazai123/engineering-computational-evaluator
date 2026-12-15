import math as m
G = 9.81

def calculate_speed(distance, time):
    try:
        distance = float(distance)
        time = float(time)
        if not m.isfinite(distance) or not m.isfinite(time):
            return "Input must be finite numbers."
        if time <= 0:
            return "Time must be greater than zero."
        if distance < 0:
            return "Distance cannot be negative."
 
        speed = distance/time
        if not m.isfinite(speed):
            return "Calculation is outside the numerical range."
        return f"Average speed: {speed:.2f} m/s"
    except OverflowError:
        return "Solution exceeded numerical limit."
    except ValueError:
        return "Invalid input. Please enter numerical values."


def calculate_acceleration(initial_velocity, final_velocity, time):
    try:
        initial_velocity = float(initial_velocity)
        final_velocity = float(final_velocity)
        time = float(time)
        if not m.isfinite(initial_velocity) or not m.isfinite(final_velocity) or not m.isfinite(time):
            return "Input must be finite numbers."
        if time <= 0:
            return "Time must be greater than zero."
    
        acceleration = (final_velocity - initial_velocity)/time
        if not m.isfinite(acceleration):
            return "Calculation is outside the numerical range."
        return f"Average acceleration: {acceleration:.2f} m/s\u00b2"
    except OverflowError:
        return "Solution exceeded numerical limit."
    except ValueError:
        return "Invalid input. Please enter numerical values."


def calculate_kinetic_energy(mass, velocity):
    try:
        mass = float(mass)
        velocity = float(velocity)
        if not m.isfinite(mass) or not m.isfinite(velocity):
            return "Input must be finite numbers."
        if mass <= 0:
            return "Mass must be greater than zero."
    
        kinetic_energy = 0.5*mass*velocity**2
        if not m.isfinite(kinetic_energy):
            return "Calculation is outside the numerical range."
        return f"Kinetic Energy: {kinetic_energy:.2f} J"
    except OverflowError:
        return "Solution exceeded numerical limit."
    except ValueError:
        return "Invalid input. Please enter numerical values."


def calculate_potential_energy(mass, height):
    try:
        mass = float(mass)
        height = float(height)
        if not m.isfinite(mass) or not m.isfinite(height):
            return "Input must be finite numbers."
        if mass <= 0:
            return "Mass must be greater than zero."
  
        potential_energy = mass*G*height
        if not m.isfinite(potential_energy):
            return "Calculation is outside our numerical range."
        return f"Potential energy: {potential_energy:.2f} J"
    except OverflowError:
        return "Solution exceeded numerical limit."
    except ValueError:
        return "Invalid input. Please enter numerical values."


def display_result(result):
    print(result)
    input("\nPress enter to continue...")


def handle_calculation(choice):
    if choice == 1:
        print("You selected Average speed.")
        distance = input("Enter distance in meters:")
        time = input("Enter time in seconds:")
        result = calculate_speed(distance, time)
        display_result(result)
    elif choice == 2:
        print("You selected Acceleration.")
        initial_velocity = input("Enter initial velocity in m/s:")
        final_velocity = input("Enter final velocity in m/s:")
        time = input("Enter time in seconds:")
        result = calculate_acceleration(initial_velocity, final_velocity, time)
        display_result(result)
    elif choice == 3:
        print("You selected Kinetic Energy.")
        mass = input("Enter mass in kg:")
        velocity = input("Enter velocity in m/s:")
        result = calculate_kinetic_energy(mass, velocity)
        display_result(result)
    elif choice == 4:
        print("You selected Potential Energy.")
        mass = input("Enter mass in kg:")
        height = input("Enter height in meters:")
        result = calculate_potential_energy(mass, height)
        display_result(result)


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

 