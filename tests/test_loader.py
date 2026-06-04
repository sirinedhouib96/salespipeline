import unittest

from unittest.mock import patch, mock_open

from src.loader import Loader
 
class TestLoader(unittest.TestCase):
 
    def setUp(self):

        self.non_existent_file_path = "path/to/nonexistent.csv"

        self.empty_file_path = "path/to/empty.csv"

        self.valid_file_path = "path/to/valid.csv"
 
    @patch('os.path.exists')

    def test_load_non_existent_file(self, mock_exists):

        mock_exists.return_value = False

        loader = Loader(self.non_existent_file_path)

        result = loader.load()

        self.assertEqual(result, [])
 
    @patch('builtins.open', new_callable=mock_open, read_data="")

    @patch('os.path.exists')

    def test_load_empty_file(self, mock_exists, mock_file):

        mock_exists.return_value = True

        loader = Loader(self.empty_file_path)

        result = loader.load()

        self.assertEqual(result, [])
 
    @patch('builtins.open', new_callable=mock_open, read_data="date,produit,quantite,prix_unitaire,region\n2023-01-01,ProductA,10,20,Region1\n2023-01-02,ProductB,5,30,Region2\n")

    @patch('os.path.exists')

    def test_load_valid_file(self, mock_exists, mock_file):

        mock_exists.return_value = True

        loader = Loader(self.valid_file_path)

        result = loader.load()

        self.assertEqual(len(result), 2)

        self.assertEqual(result[0]['produit'], 'ProductA')

        self.assertEqual(result[1]['produit'], 'ProductB')
 
if __name__ == '__main__':

    unittest.main()
 