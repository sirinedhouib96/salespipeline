import os
import csv

class Loader:
    def __init__(self, file_path):
        self.file_path = file_path

    def load(self):
        # Check if the file exists
        if not os.path.exists(self.file_path):
            return []
        
        # Read the CSV file
        with open(self.file_path, mode='r', newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            
            # Return list of dictionaries
            data = [row for row in reader]
            
            # Return empty list if file is empty
            if len(data) == 0:
                return []
            return data
