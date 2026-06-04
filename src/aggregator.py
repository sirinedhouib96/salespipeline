class Aggregator:
    def __init__(self, sales_data):
        self.sales_data = sales_data

    def get_ca_par_produit(self):
        ca_par_produit = {}
        for entry in self.sales_data:
            produit = entry['produit']
            ca = int(entry['quantite']) * float(entry['prix_unitaire'])
            if produit in ca_par_produit:
                ca_par_produit[produit] += ca
            else:
                ca_par_produit[produit] = ca
        return ca_par_produit

    def get_ca_par_region(self):
        ca_par_region = {}
        for entry in self.sales_data:
            region = entry['region']
            ca = int(entry['quantite']) * float(entry['prix_unitaire'])
            if region in ca_par_region:
                ca_par_region[region] += ca
            else:
                ca_par_region[region] = ca
        return ca_par_region
