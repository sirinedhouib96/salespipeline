class Reporter:
    def __init__(self, ca_par_produit, ca_par_region):
        self.ca_par_produit = ca_par_produit
        self.ca_par_region = ca_par_region

    def generate_summary(self):
        # Calculate top product
        top_produit = max(self.ca_par_produit, key=self.ca_par_produit.get)
        # Calculate top region
        top_region = max(self.ca_par_region, key=self.ca_par_region.get)
        # Calculate total CA
        ca_total = sum(self.ca_par_produit.values())
        
        return {
            'top_produit': top_produit,
            'top_region': top_region,
            'ca_total': ca_total
        }
