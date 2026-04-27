import unittest
from converters.weight_converter import WeightConverter

class TestWeightConverter(unittest.TestCase):

    def test_kg_to_mg(self):
        result = WeightConverter.convert(1, "kg", "mg")
        self.assertEqual(result, 1000)
        
    def test_mg_to_kg(self):
        result = WeightConverter.convert(1, "mg", "kg")
        self.assertEqual(result, 1)

        
    def test_kg_to_g(self):
        result = WeightConverter.convert(1, "kg", "g")
        self.assertEqual(result, 1000)

    def test_g_to_kg(self):
        result = WeightConverter.convert(1000, "g", "kg")
        self.assertEqual(result, 1)
        
    def test_kg_to_mg(self):
        result = WeightConverter.convert(1, "kg", "mg")
        self.assertEqual(result, 1000000)

    def test_mg_to_kg(self):
        result = WeightConverter.convert(1000000, "mg", "kg")
        self.assertEqual(result, 1)

    def test_kg_to_oz(self):
        result = WeightConverter.convert(0.0283495, "kg", "oz")
        self.assertEqual(result, 1)

    def test_oz_to_kg(self):
        result = WeightConverter.convert(1, "oz", "kg")
        self.assertEqual(result, 0.03)
    
    def test_kg_to_lb(self):
        result = WeightConverter.convert(0.453592, "kg", "lb")
        self.assertEqual(result, 1)

    def test_lb_to_kg(self):
        result = WeightConverter.convert(1, "lb", "kg")
        self.assertEqual(result, 0.45)