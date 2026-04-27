import unittest
from converters.temperature_converter import TempConverter

class TestTempConverter(unittest.TestCase):

    def test_k_to_c(self):
        result = TempConverter.convert(1, "k", "c")
        self.assertEqual(result, -272.15)
        
    def test_c_to_k(self):
        result = TempConverter.convert(-272.15, "c", "k")
        self.assertEqual(result, 1)

        
    def test_k_to_f(self):
        result = TempConverter.convert(1, "k", "f")
        self.assertEqual(result, -457.87)

    def test_f_to_k(self):
        result = TempConverter.convert(-457.87, "f", "k")
        self.assertEqual(result, 1)

    # 0 Celsius 
    def test_zero_c_to_k(self):
        result = TempConverter.convert(0, "c", "k")
        self.assertEqual(result, 273.15)

    def test_zero_c_to_f(self):
        result = TempConverter.convert(0, "c", "k")
        self.assertEqual(result, 273.15)
    
    # Negative temperatures
    def test_negative_c_to_f(self):
        result = TempConverter.convert(-40, "c", "f")
        self.assertEqual(result, -40)

    def test_f_to_c(self):
        result = TempConverter.convert(-40, "f", "c")
        self.assertEqual(result, -40)
    
