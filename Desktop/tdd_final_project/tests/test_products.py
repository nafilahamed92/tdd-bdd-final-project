def test_read_a_product(self):
    """It should Read a Product"""
    product = Product(name="Hat", description="A red fedora", price=59.95, category="Clothes", available=True)
    self.assertIsNone(product.id)
    product.create()
    self.assertIsNotNone(product.id)

    # Read it back
    found = Product.find(product.id)
    self.assertEqual(found.id, product.id)
    self.assertEqual(found.name, product.name)
    self.assertEqual(found.description, product.description)
    self.assertEqual(found.price, product.price)
    self.assertEqual(found.category, product.category)
    self.assertEqual(found.available, product.available)


def test_update_a_product(self):
    """It should Update a Product"""
    product = Product(name="Book", description="A fiction novel", price=19.99, category="Books", available=True)
    product.create()
    self.assertIsNotNone(product.id)

    # Update fields
    product.name = "Updated Book"
    product.description = "An updated fiction novel"
    product.price = 24.99
    product.category = "Updated Books"
    product.available = False
    product.update()

    # Fetch again
    updated = Product.find(product.id)
    self.assertEqual(updated.name, "Updated Book")
    self.assertEqual(updated.description, "An updated fiction novel")
    self.assertEqual(updated.price, 24.99)
    self.assertEqual(updated.category, "Updated Books")
    self.assertEqual(updated.available, False)


    def test_list_all_products(self):
    """It should List all Products"""
    # Clear any existing products
    Product.remove_all()

    # Create multiple products
    product1 = Product(name="Pen", description="Blue ink pen", price=5.0)
    product1.create()

    product2 = Product(name="Notebook", description="200 pages", price=15.0)
    product2.create()

    product3 = Product(name="Bag", description="School bag", price=25.0)
    product3.create()

    products = Product.all()
    self.assertEqual(len(products), 3)
    names = [p.name for p in products]
    self.assertIn("Pen", names)
    self.assertIn("Notebook", names)
    self.assertIn("Bag", names)

    def test_serialize_a_product(self):
    """It should serialize a Product"""
    product = Product(name="Camera", description="DSLR camera", price=799.99)
    product.create()

    data = product.serialize()
    self.assertIsInstance(data, dict)
    self.assertEqual(data["name"], "Camera")
    self.assertEqual(data["description"], "DSLR camera")
    self.assertEqual(data["price"], 799.99)
    self.assertIn("id", data)

    def test_list_all_products(self):
    """It should list all Products"""
    Product(name="Product1", description="First", price=10.0).create()
    Product(name="Product2", description="Second", price=20.0).create()

    product_list = Product.all()
    self.assertGreaterEqual(len(product_list), 2)
    names = [p.name for p in product_list]
    self.assertIn("Product1", names)
    self.assertIn("Product2", names)

    def test_find_product_by_id(self):
    """It should Find a Product by ID"""
    product = Product(name="Keyboard", description="Mechanical", price=150.0)
    product.create()

    found = Product.find(product.id)
    self.assertIsNotNone(found)
    self.assertEqual(found.id, product.id)
    self.assertEqual(found.name, "Keyboard")
    self.assertEqual(found.description, "Mechanical")

    def test_find_product_by_name(self):
    """It should Find Products by Name"""
    Product(name="Notebook", description="200 pages", price=20.0).create()
    Product(name="Notebook", description="300 pages", price=30.0).create()

    results = Product.find_by_name("Notebook")
    self.assertEqual(len(results), 2)
    for product in results:
        self.assertEqual(product.name, "Notebook")


    def test_find_product_by_category(self):
    """It should Find Products by Category"""
    Product(name="Mouse", description="Wireless mouse", price=25.0, category="Accessories").create()
    Product(name="Keyboard", description="Mechanical keyboard", price=75.0, category="Accessories").create()
    Product(name="Laptop", description="Business laptop", price=999.0, category="Electronics").create()

    results = Product.find_by_category("Accessories")
    self.assertEqual(len(results), 2)
    for product in results:
        self.assertEqual(product.category, "Accessories")

    def test_find_product_by_availability(self):
    """It should Find Products by Availability"""
    Product(name="Notebook", description="Ruled notebook", price=5.0, availability="In Stock").create()
    Product(name="Pen", description="Ball pen", price=2.0, availability="Out of Stock").create()
    Product(name="Stapler", description="Mini stapler", price=10.0, availability="In Stock").create()

    results = Product.find_by_availability("In Stock")
    self.assertGreaterEqual(len(results), 1)
    for product in results:
        self.assertEqual(product.availability, "In Stock")


    def test_deserialize_invalid_data(self):
    """It should Raise an error on bad data during deserialization"""
    product = Product()
    bad_data = "this is not a dictionary"
    with self.assertRaises(DataValidationError):
        product.deserialize(bad_data)
