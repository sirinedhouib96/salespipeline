class Cleaner:
    @staticmethod
    def validate_row(row):
        return (
            Cleaner.validate_quantity(row.get('quantite')) and
            Cleaner.validate_unit_price(row.get('prix_unitaire')) and
            Cleaner.validate_date(row.get('date')) and
            Cleaner.validate_non_empty(row.get('produit')) and
            Cleaner.validate_non_empty(row.get('region'))
        )

    @staticmethod
    def validate_quantity(quantity):
        try:
            return int(quantity) > 0
        except (ValueError, TypeError):
            return False

    @staticmethod
    def validate_unit_price(unit_price):
        try:
            return float(unit_price) > 0
        except (ValueError, TypeError):
            return False

    @staticmethod
    def validate_date(date):
        from datetime import datetime
        try:
            datetime.strptime(date, '%Y-%m-%d')
            return True
        except (ValueError, TypeError):
            return False

    @staticmethod
    def validate_non_empty(field):
        return field is not None and field.strip() != ''

    @staticmethod
    def validate_region(region):
        regions_valides = ['Nord', 'Sud', 'Est', 'Ouest', 'Centre']
        return region in regions_valides