from faker import Faker
from tabulate import tabulate

fake = Faker('fr_FR')

headers = ["Nom", "Email", "Ville"]
table = []

for x in range(3):
    element = [fake.name(), fake.ascii_safe_email(), fake.city()]
    table.append(element)

print(tabulate(table, headers, tablefmt="simple"))