from behave import given
from tests.factories import create_fake_product
from service.routes import app

@given("the system has sample products loaded")
def step_impl(context):
    client = app.test_client()
    for _ in range(5):
        client.post("/products", json=create_fake_product())
