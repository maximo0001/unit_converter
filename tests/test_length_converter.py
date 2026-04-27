import unittest
from converters.length_converter import LengthConverter

class TestLengthConverter(unittest.TestCase):

    def test_m_to_km(self):
        result = LengthConverter.convert(1000, "m", "km")
        self.assertEqual(result, 1)
        
    def test_km_to_m(self):
        result = LengthConverter.convert(1, "km", "m")
        self.assertEqual(result, 1000)

        
    def test_m_to_cm(self):
        result = LengthConverter.convert(1, "m", "cm")
        self.assertEqual(result, 100)

    def test_cm_to_m(self):
        result = LengthConverter.convert(100, "cm", "m")
        self.assertEqual(result, 1)
        
    def test_m_to_mm(self):
        result = LengthConverter.convert(1, "m", "mm")
        self.assertEqual(result, 1000)

    def test_mm_to_m(self):
        result = LengthConverter.convert(1000, "mm", "m")
        self.assertEqual(result, 1)
    