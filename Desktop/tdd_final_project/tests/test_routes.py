import unittest
from service.routes import app
from tests.factories import create_fake_product

class TestRoutes(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_add_and_list_products(self):
        product = create_fake_product()
        post_resp = self.client.post("/products", json=product)
        self.assertEqual(post_resp.status_code, 201)

        get_resp = self.client.get("/products")
        self.assertEqual(get_resp.status_code, 200)
        self.assertTrue(any(p["name"] == product["name"] for p in get_resp.get_json()))
