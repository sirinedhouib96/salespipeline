import sys

from src.loader import Loader

from src.cleaner import Cleaner

from src.aggregator import Aggregator

from src.reporter import Reporter
 
if __name__ == "__main__":

    if len(sys.argv) < 2:

        print("Usage: python main.py <path_to_csv_file>")

        sys.exit(1)
 
    csv_file_path = sys.argv[1]
 
    data = Loader(csv_file_path).load()

    clean_data = [row for row in data if Cleaner.validate_row(row)]
 
    aggregator = Aggregator(clean_data)

    ca_par_produit = aggregator.get_ca_par_produit()

    ca_par_region = aggregator.get_ca_par_region()
 
    reporter = Reporter(ca_par_produit, ca_par_region)

    summary = reporter.generate_summary()
 
    print(summary)
 