import unittest
from src.cleaner import Cleaner

class TestCleaner(unittest.TestCase):

    def test_validate_quantity(self):
        self.assertFalse(Cleaner.validate_quantity('0'))
        self.assertFalse(Cleaner.validate_quantity('-1'))
        self.assertFalse(Cleaner.validate_quantity('abc'))
        self.assertTrue(Cleaner.validate_quantity('1'))

    def test_validate_unit_price(self):
        self.assertFalse(Cleaner.validate_unit_price('0'))
        self.assertFalse(Cleaner.validate_unit_price('-1.0'))
        self.assertFalse(Cleaner.validate_unit_price('abc'))
        self.assertTrue(Cleaner.validate_unit_price('0.01'))

    def test_validate_date(self):
        self.assertFalse(Cleaner.validate_date('2020/12/01'))
        self.assertFalse(Cleaner.validate_date('01-12-2020'))
        self.assertFalse(Cleaner.validate_date('2020-13-01'))
        self.assertTrue(Cleaner.validate_date('2020-12-01'))

    def test_validate_non_empty(self):
        self.assertFalse(Cleaner.validate_non_empty(''))
        self.assertFalse(Cleaner.validate_non_empty('   '))
        self.assertTrue(Cleaner.validate_non_empty('product'))

if __name__ == '__main__':
    unittest.main()