import unittest
import physics
class TestPhysicsToolkit(unittest.TestCase):
    
    def test_calculate_speed(self):
        result = physics.calculate_speed(100,50)
        self.assertEqual(result,2.0)
    
    def test_calculate_speed_zero_time(self):
        with self.assertRaisesRegex(ValueError,"Time must be greater than zero."):
            physics.calculate_speed(100,0)
    
    def test_calculate_speed_negative_distance(self):
        with self.assertRaisesRegex(ValueError,"Distance cannot be negative."):
            physics.calculate_speed(-100,3)
    
    def test_calculate_speed_invalid_input(self):
        with self.assertRaisesRegex(ValueError,"Invalid input. Please enter numerical values."):
            physics.calculate_speed("hello",12)
    
    def test_calculate_speed_infinity(self):
        with self.assertRaisesRegex(ValueError,"Input must be finite numbers."):
            physics.calculate_speed(float("inf"), 20)    
    
    def test_calculate_speed_nan(self):
        with self.assertRaisesRegex(ValueError,"Input must be finite numbers."):
            physics.calculate_speed(float("nan"), 20)
    
    def test_calculate_speed_overflow(self):
        with self.assertRaisesRegex(ValueError,"Calculation is outside the numerical range."):
            physics.calculate_speed(1e308, 1e-308)
    
    def test_calculate_acceleration(self):
        result = physics.calculate_acceleration(10, 30, 5)
        self.assertEqual(result, 4.0)
    
    def test_calculate_acceleration_zero_time(self):
        with self.assertRaisesRegex(ValueError,"Time must be greater than zero."):
            physics.calculate_acceleration(10, 30, 0)

    def test_calculate_acceleration_invalid_input(self):
        with self.assertRaisesRegex(ValueError,"Invalid input. Please enter numerical values."):
            physics.calculate_acceleration("hello", 30, 5)
    
    def test_calculate_acceleration_negative_time(self):
        with self.assertRaisesRegex(ValueError, "Time must be greater than zero."):
            physics.calculate_acceleration(10, 30, -5)
        

    def test_calculate_kinetic_energy(self):
        result = physics.calculate_kinetic_energy(10, 5)
        self.assertEqual(result,125.0)

    def test_calculate_kinetic_energy_zero_mass(self):
        with self.assertRaisesRegex(ValueError, "Mass must be greater than zero."):
            physics.calculate_kinetic_energy(0, 5)  

    def test_calculate_kinetic_energy_negative_mass(self):
        with self.assertRaisesRegex(ValueError,"Mass must be greater than zero."):
            physics.calculate_kinetic_energy(-10, 5)

    def test_calculate_kinetic_energy_negative_velocity(self):
        result = physics.calculate_kinetic_energy(10, -5)
        self.assertEqual(result, 125.0)

    def test_calculate_kinetic_energy_invalid_input(self):
        with self.assertRaisesRegex(ValueError,"Invalid input. Please enter numerical values."):
            physics.calculate_kinetic_energy("hello", 5)
        
    def test_calculate_kinetic_energy_infinity(self):
        with self.assertRaisesRegex(ValueError,"Input must be finite numbers."):
            physics.calculate_kinetic_energy(float("inf"), 5)
        
    def test_calculate_kinetic_energy_nan(self):
        with self.assertRaisesRegex(ValueError,"Input must be finite numbers."):
            physics.calculate_kinetic_energy(float("nan"), 5)
        
    def test_calculate_kinetic_energy_overflow(self):
        with self.assertRaisesRegex(ValueError, "Calculation is outside the numerical range."):
            physics.calculate_kinetic_energy(1e308, 1e308)
    
    def test_calculate_potential_energy(self):
        result = physics.calculate_potential_energy(10, 5)
        self.assertAlmostEqual(result, 490.50)

    def test_calculate_potential_energy_zero_mass(self):    
        with self.assertRaisesRegex(ValueError, "Mass must be greater than zero."):
            physics.calculate_potential_energy(0, 5)

    def test_calculate_potential_energy_negative_mass(self):    
        with self.assertRaisesRegex(ValueError,"Mass must be greater than zero."):
            physics.calculate_potential_energy(-10, 5)

    def test_calculate_potential_energy_zero_height(self):  
        result = physics.calculate_potential_energy(10, 0)
        self.assertEqual(result, 0.0)

    def test_calculate_potential_energy_negative_height(self):
        result = physics.calculate_potential_energy(10, -5)
        self.assertAlmostEqual(result, -490.50)

    def test_calculate_potential_energy_invalid_input(self):
        with self.assertRaisesRegex(ValueError,"Invalid input. Please enter numerical values."):
            physics.calculate_potential_energy("hello", 5)

    def test_calculate_potential_energy_infinity(self):
        with self.assertRaisesRegex(ValueError,"Input must be finite numbers."):
            physics.calculate_potential_energy(float("inf"), 5)

    def test_calculate_potential_energy_nan(self):
        with self.assertRaisesRegex(ValueError,"Input must be finite numbers."):
            physics.calculate_potential_energy(float("nan"), 5)

    def test_calculate_potential_energy_overflow(self):
        with self.assertRaisesRegex(ValueError,"Calculation is outside the numerical range."):
            physics.calculate_potential_energy(1e308, 1e308)

    def test_calculate_kinetic_energy_overflow_exception(self):
        with self.assertRaisesRegex(ValueError,"Calculation is outside the numerical range."):
            physics.calculate_kinetic_energy(1, 1e308)

    
    def test_calculate_acceleration_overflow(self):
        with self.assertRaisesRegex(ValueError,"Calculation is outside the numerical range."):
            physics.calculate_acceleration(-1e308, 1e308, 1)
    
        
    def test_calculate_speed_type_error(self):
        with self.assertRaisesRegex(ValueError,"Invalid input. Please enter numerical values."):
            physics.calculate_speed(None, 10)
        
    def test_calculate_acceleration_type_error(self):
        with self.assertRaisesRegex(ValueError,"Invalid input. Please enter numerical values."):
            physics.calculate_acceleration(None, 10, 5)

    def test_calculate_kinetic_energy_type_error(self):
        with self.assertRaisesRegex(ValueError,"Invalid input. Please enter numerical values."):
            physics.calculate_kinetic_energy(None, 10)

    def test_calculate_potential_energy_type_error(self):
        with self.assertRaisesRegex(ValueError, "Invalid input. Please enter numerical values."):
            physics.calculate_potential_energy(None, 10)
        



