import unittest
import main
class TestPhysicsToolkit(unittest.TestCase):
    def test_calculate_speed(self):
        result = main.calculate_speed(100,50)
        self.assertEqual(result,"Average speed: 2.00 m/s")
    def test_calculate_speed_zero_time(self):
        result = main.calculate_speed(100,0)
        self.assertEqual(result,"Time must be greater than zero.")
    def test_calculate_speed_negative_distance(self):
        result = main.calculate_speed(-100,3)
        self.assertEqual(result,"Distance cannot be negative.")
    def test_calculate_speed_invalid_input(self):
        result = main.calculate_speed("hello",12)
        self.assertEqual(result,"Invalid input. Please enter numerical values.")
    def test_calculate_speed_infinity(self):
        result = main.calculate_speed(float("inf"), 20)
        self.assertEqual(result, "Input must be finite numbers.")

    def test_calculate_speed_nan(self):
        result = main.calculate_speed(float("nan"), 20)
        self.assertEqual(result, "Input must be finite numbers.")
    def test_calculate_speed_overflow(self):
        result = main.calculate_speed(1e308, 1e-308)
        self.assertEqual(result, "Calculation is outside the numerical range.")
    def test_calculate_acceleration(self):
        result = main.calculate_acceleration(10, 30, 5)
        self.assertEqual(result, "Average acceleration: 4.00 m/s²")
    
    def test_calculate_acceleration_zero_time(self):
        result = main.calculate_acceleration(10, 30, 0)
        self.assertEqual(result,"Time must be greater than zero.")

    def test_calculate_acceleration_invalid_input(self):
        result = main.calculate_acceleration("hello", 30, 5)
        self.assertEqual(result,"Invalid input. Please enter numerical values.")

    def test_calculate_acceleration_negative_time(self):
        result = main.calculate_acceleration(10, 30, -5)
        self.assertEqual(result,"Time must be greater than zero.")

    def test_calculate_kinetic_energy(self):
        result = main.calculate_kinetic_energy(10, 5)
        self.assertEqual(result, "Kinetic Energy: 125.00 J")

    def test_calculate_kinetic_energy_zero_mass(self):
        result = main.calculate_kinetic_energy(0, 5)
        self.assertEqual(result, "Mass must be greater than zero.")

    def test_calculate_kinetic_energy_negative_mass(self):
        result = main.calculate_kinetic_energy(-10, 5)
        self.assertEqual(result, "Mass must be greater than zero.")

    def test_calculate_kinetic_energy_negative_velocity(self):
        result = main.calculate_kinetic_energy(10, -5)
        self.assertEqual(result, "Kinetic Energy: 125.00 J")

    def test_calculate_kinetic_energy_invalid_input(self):
        result = main.calculate_kinetic_energy("hello", 5)
        self.assertEqual(result,"Invalid input. Please enter numerical values.")

    def test_calculate_kinetic_energy_infinity(self):
        result = main.calculate_kinetic_energy(float("inf"), 5)
        self.assertEqual(result,"Input must be finite numbers.")

    def test_calculate_kinetic_energy_nan(self):
        result = main.calculate_kinetic_energy(float("nan"), 5)
        self.assertEqual(
        result,"Input must be finite numbers.")

    def test_calculate_kinetic_energy_overflow(self):
        result = main.calculate_kinetic_energy(1e308, 1e308)
        self.assertEqual(result,"Solution exceeded numerical limit.")
    
    def test_calculate_potential_energy(self):
        result = main.calculate_potential_energy(10, 5)
        self.assertEqual(result, "Potential energy: 490.50 J")

    def test_calculate_potential_energy_zero_mass(self):    
        result = main.calculate_potential_energy(0, 5)
        self.assertEqual(result, "Mass must be greater than zero.")

    def test_calculate_potential_energy_negative_mass(self):    
        result = main.calculate_potential_energy(-10, 5)
        self.assertEqual(result, "Mass must be greater than zero.")

    def test_calculate_potential_energy_zero_height(self):  
        result = main.calculate_potential_energy(10, 0)
        self.assertEqual(result, "Potential energy: 0.00 J")

    def test_calculate_potential_energy_negative_height(self):
        result = main.calculate_potential_energy(10, -5)
        self.assertEqual(result, "Potential energy: -490.50 J")

    def test_calculate_potential_energy_invalid_input(self):
        result = main.calculate_potential_energy("hello", 5)
        self.assertEqual(result,"Invalid input. Please enter numerical values.")

    def test_calculate_potential_energy_infinity(self):
        result = main.calculate_potential_energy(float("inf"), 5)
        self.assertEqual(result,"Input must be finite numbers.")

    def test_calculate_potential_energy_nan(self):
        result = main.calculate_potential_energy(float("nan"), 5)
        self.assertEqual(result,"Input must be finite numbers.")

    def test_calculate_potential_energy_overflow(self):
        result = main.calculate_potential_energy(1e308, 1e308)
        self.assertEqual(result,"Calculation is outside the numerical range.")

    def test_calculate_kinetic_energy_overflow_exception(self):
        result = main.calculate_kinetic_energy(1, 1e308)
        self.assertEqual(result,"Solution exceeded numerical limit.")

    def test_calculate_speed_overflow_exception(self):
        result = main.calculate_speed(1e308, 1e-308)
        self.assertEqual(result,"Calculation is outside the numerical range.")
    
    def test_calculate_acceleration_overflow(self):
        result = main.calculate_acceleration(-1e308, 1e308, 1)
        self.assertEqual(result,"Calculation is outside the numerical range.")
    
    def test_calculate_potential_energy_non_finite_result(self):
        result = main.calculate_potential_energy(1e308, 1e308)
        self.assertEqual(result,"Calculation is outside the numerical range.")

    def test_calculate_speed_type_error(self):
        result = main.calculate_speed(None, 10)
        self.assertEqual(result, "Invalid input. Please enter numerical values.")

    def test_calculate_acceleration_type_error(self):
        result = main.calculate_acceleration(None, 10, 5)
        self.assertEqual(result, "Invalid input. Please enter numerical values.")

    def test_calculate_kinetic_energy_type_error(self):
        result = main.calculate_kinetic_energy(None, 10)
        self.assertEqual(result, "Invalid input. Please enter numerical values.")

    def test_calculate_potential_energy_type_error(self):
        result = main.calculate_potential_energy(None, 10)
        self.assertEqual(result, "Invalid input. Please enter numerical values.")



