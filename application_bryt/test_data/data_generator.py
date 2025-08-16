from faker import Faker
import random

fake = Faker('en_IN')

def generate_fake_full_name():
    return fake.name()

def generate_fake_first_name():
    return fake.first_name()

def generate_fake_last_name():
    return fake.last_name()

def generate_fake_address():
    return fake.address().replace('\n', ', ')

def generate_fake_mobile_number():
    """
    Generates an Indian mobile number starting with 7, 8, or 9
    """
    prefix = random.choice(['7', '8', '9'])
    number = ''.join([str(random.randint(0, 9)) for _ in range(9)])
    return f"+91{prefix}{number}"

def generate_fake_roll_number(prefix="BRYT", year=2025):
    """
    Example format: BRYT20250023
    """
    serial = random.randint(1, 9999)
    return f"{prefix}{year}{serial:04d}"

