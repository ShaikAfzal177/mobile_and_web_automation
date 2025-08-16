import os
import json
import random
from ..test_data.data_generator import fake

def load_product_payload():
    file_path = os.path.join(os.path.dirname(__file__), '..', 'test_data', 'test.json')
    with open(file_path, 'r') as file:
        return json.load(file)

def generate_product_payload():
    return {
        "name": fake.word().capitalize(),
        "category": "Mobile",
        "price": fake.random_int(min=10000, max=100000)
    }

def generate_random_teacher_data():
    salutations = ["Mr", "Mrs", "Ms", "Dr"]
    return {
        "salutation": random.choice(salutations),
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "friendly_name": fake.first_name(),
        "phone": fake.phone_number()[:10]
    }