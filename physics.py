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
    