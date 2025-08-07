import unittest
from models import Product

class TestProductModel(unittest.TestCase):

    def setUp(self):
        self.product = Product("Laptop", "Electronics", 1000, "In Stock")

    def test_read(self):
        self.assertEqual(self.product.name, "Laptop")

    def test_update(self):
        self.product.name = "Tablet"
        self.assertEqual(self.product.name, "Tablet")

    def test_delete(self):
        result = self.product.delete()
        self.assertTrue(result)

    def test_list_all(self):
        products = Product.list_all()
        self.assertIsInstance(products, list)

    def test_find_by_name(self):
        result = Product.find_by_name("Laptop")
        self.assertTrue(all("Laptop" in p.name for p in result))

    def test_find_by_category(self):
        result = Product.find_by_category("Electronics")
        self.assertTrue(all(p.category == "Electronics" for p in result))

    def test_find_by_availability(self):
        result = Product.find_by_availability("In Stock")
        self.assertTrue(all(p.availability == "In Stock" for p in result))


    def test_create_a_product(self):
    """It should Create a Product"""
    product = Product(name="Hat", description="A red fedora", price=59.95)
    self.assertIsNone(product.id)
    product.create()
    self.assertIsNotNone(product.id)
    self.assertEqual(product.name, "Hat")
    self.assertEqual(product.description, "A red fedora")
    self.assertEqual(product.price, 59.95)
