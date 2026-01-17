# test_unit_converter.py
import unittest
from tools.unit_converter import convert_unit

class TestUnitConverter(unittest.TestCase):

    def test_length_conversion(self):
        self.assertAlmostEqual(convert_unit(100, 'km', 'mile'), 62.1371, places=4)
        self.assertAlmostEqual(convert_unit(5280, 'foot', 'mile'), 1.0, places=4)

    

    def test_weight_conversion(self):
        self.assertAlmostEqual(convert_unit(1, 'kg', 'pound'), 2.20462, places=4)
        self.assertAlmostEqual(convert_unit(1000, 'gram', 'kg'), 1.0, places=2)

    def test_volume_conversion(self):
        self.assertAlmostEqual(convert_unit(1, 'liter', 'gallon'), 0.264172, places=5)

    def test_speed_conversion(self):
        self.assertAlmostEqual(convert_unit(60, 'mph', 'km/h'), 96.5606, places=4)

    def test_invalid_unit(self):
        with self.assertRaises(ValueError):
            convert_unit(10, 'xyz', 'meter')

    def test_incompatible_units(self):
        with self.assertRaises(ValueError):
            convert_unit(100, 'km', 'kg')  

    def test_case_insensitivity(self):
        self.assertAlmostEqual(convert_unit(100, 'km', 'mile'), 62.1371, places=4)   
        

if __name__ == '__main__':
    unittest.main()