from faker import Faker
import random

fake = Faker()

def create_fake_product():
    return {
        "name": fake.word(),
        "category": random.choice(["Electronics", "Clothing", "Books"]),
        "price": round(random.uniform(10, 500), 2),
        "availability": random.choice(["In Stock", "Out of Stock"])
    }
