import unittest
from src.aggregator import Aggregator

class TestAggregator(unittest.TestCase):
    def setUp(self):
        # Set up mock data for tests
        self.sales_data = [
            {'produit': 'A', 'region': 'Nord', 'quantite': 10, 'prix_unitaire': 10},
            {'produit': 'B', 'region': 'Sud', 'quantite': 15, 'prix_unitaire': 10},
            {'produit': 'A', 'region': 'Sud', 'quantite': 20, 'prix_unitaire': 10},
            {'produit': 'B', 'region': 'Nord', 'quantite': 25, 'prix_unitaire': 10}
        ]
        self.aggregator = Aggregator(self.sales_data)

    def test_ca_total_par_produit(self):
        expected_ca_par_produit = {
            'A': 300,  # (10 * 10) + (20 * 10)
            'B': 400   # (15 * 10) + (25 * 10)
        }
        self.assertEqual(self.aggregator.get_ca_par_produit(), expected_ca_par_produit)

    def test_ca_total_par_region(self):
        expected_ca_par_region = {
            'Nord': 350,  # (10 * 10) + (25 * 10)
            'Sud': 350   # (15 * 10) + (20 * 10)
        }
        self.assertEqual(self.aggregator.get_ca_par_region(), expected_ca_par_region)

    def test_liste_vide(self):
        aggregator_vide = Aggregator([])
        self.assertEqual(aggregator_vide.get_ca_par_produit(), {})
        self.assertEqual(aggregator_vide.get_ca_par_region(), {})

if __name__ == '__main__':
    unittest.main()