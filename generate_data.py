import random
from datetime import datetime, timedelta
from faker import Faker
import csv


def generate_data(num: int) -> list[dict]:
    res = []
    fake = Faker()
    today = datetime.today().date()
    departments = ["HR", "Engineering", "Marketing", "Sales", "Finance", "Support", "Legal", "Operations"]
    for _ in range(num):
        hired_date = today - timedelta(days=random.randint(0, 365 * 20))
        birthday = today - timedelta(days=random.randint(365 * 20, 365 * 60))
        res.append({
            'name': fake.name(),
            'hired_date': hired_date.isoformat(),
            'department': random.choice(departments),
            'birthday': birthday.isoformat()
            })
    return res


def data_into_csv(data: list[dict], filename="database.csv"):
    with open(filename, 'w', newline='') as file:
        fieldnames = ['name', 'hired_date', 'department', 'birthday']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
