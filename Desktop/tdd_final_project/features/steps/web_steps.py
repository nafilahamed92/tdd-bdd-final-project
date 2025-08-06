from behave import when, then
from service.routes import app
import json

client = app.test_client()

@when("I request all products")
def step_impl(context):
    context.response = client.get("/products")

@then("I should receive a list of products")
def step_impl(context):
    data = json.loads(context.response.data)
    assert isinstance(data, list)
    assert len(data) > 0

@when('I search products by category "{category}"')
def step_impl(context, category):
    context.response = client.get(f"/products?category={category}")

@then('I should receive only products in category "{category}"')
def step_impl(context, category):
    data = json.loads(context.response.data)
    assert all(p["category"] == category for p in data)
