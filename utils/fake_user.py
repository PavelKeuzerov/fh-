from faker import Faker
import random
from datetime import datetime
import uuid

fake = Faker("en_US")

MOVIE_FIRST_NAMES = [
    "Luke", "Tony", "Bruce", "Peter", "John", "Neo", "Harry", "Indiana",
    "Clark", "Diana", "Natasha", "Steve", "Wade", "James", "Logan",
    "Thor", "Loki", "Bruce", "Barry", "Arthur", "Selina", "Harley",
    "Anakin", "ObiWan", "Padme", "Leia", "Han", "Kylo", "Rey", "Finn",
    "Sam", "Frodo", "Bilbo", "Gandalf", "Aragorn", "Legolas", "Gimli",
    "Sauron", "Vader", "Yoda", "Neo", "Trinity", "Morpheus", "Rambo",
    "Rocky", "Forrest", "Indiana", "Jack", "James", "Peter"
]

MOVIE_LAST_NAMES = [
    "Skywalker", "Stark", "Wayne", "Parker", "Wick", "Reeves", "Potter", "Jones",
    "Kent", "Prince", "Romanoff", "Rogers", "Wilson", "Logan", "Odinson",
    "Laufeyson", "Bane", "Allen", "Curry", "Parker", "Quinn", "Skywalker",
    "Kenobi", "Amidala", "Organa", "Solo", "Ren", "Palpatine", "Baggins",
    "Grey", "Aragorn", "Greenleaf", "Gimli", "Mordor", "Vader", "Yoda",
    "Anderson", "Smith", "Johns", "Rambo", "Balboa", "Jones", "McClane"
]

def generate_user():
    first_name = random.choice(MOVIE_FIRST_NAMES).capitalize()
    last_name = random.choice(MOVIE_LAST_NAMES).capitalize()
    full_name = f"{first_name} {last_name}"

    date_part = datetime.now().strftime("%m%d")  # месяц и день
    unique_id = uuid.uuid4().hex[:4]  # первые 4 символа UUID
    email = f"{date_part}_{unique_id}@test.fh.co"

    return {
        "full_name": full_name,
        "email": email
    }


