class Product:
    _products = []  # In-memory "database"

    def __init__(self, name, category, price, availability):
        self.name = name
        self.category = category
        self.price = price
        self.availability = availability
        self.__class__._products.append(self)

    def delete(self):
        """Remove product from store"""
        try:
            self.__class__._products.remove(self)
            return True
        except ValueError:
            return False

    @classmethod
    def list_all(cls):
        """Return all products"""
        return cls._products

    @classmethod
    def find_by_name(cls, name):
        return [p for p in cls._products if name.lower() in p.name.lower()]

    @classmethod
    def find_by_category(cls, category):
        return [p for p in cls._products if p.category == category]

    @classmethod
    def find_by_availability(cls, availability):
        return [p for p in cls._products if p.availability == availability]
