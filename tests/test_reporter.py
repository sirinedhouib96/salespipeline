import unittest
from src.reporter import Reporter 

class TestReporter(unittest.TestCase):
    def setUp(self):
        # Mock data for testing
        self.ca_par_produit = {
            'A': 300,
            'B': 400
        }
        self.ca_par_region = {
            'Nord': 350,
            'Sud': 350
        }
        self.reporter = Reporter(self.ca_par_produit, self.ca_par_region)

    def test_generate_summary(self):
        expected_summary = {
            'top_produit': 'B',
            'top_region': 'Nord',  # or 'Sud', assuming Nord and Sud have same CA
            'ca_total': 700
        }
        summary = self.reporter.generate_summary()
        # Check the top produit
        self.assertEqual(summary['top_produit'], expected_summary['top_produit'])
        # Check if the top_region is valid
        self.assertIn(summary['top_region'], ['Nord', 'Sud'])
        # Verify the total CA
        self.assertEqual(summary['ca_total'], expected_summary['ca_total'])

if __name__ == '__main__':
    unittest.main()
