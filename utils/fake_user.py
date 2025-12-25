import json

from faker import Faker
import random
from datetime import datetime
import uuid
from pathlib import Path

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

COUNTER_FILE = Path(".daily_user_counter.json")

# def generate_user():
#     first_name = random.choice(MOVIE_FIRST_NAMES).capitalize()
#     last_name = random.choice(MOVIE_LAST_NAMES).capitalize()
#     full_name = f"{first_name} {last_name}"
#
#     date_part = datetime.now().strftime("%m%d")
#     unique_id = uuid.uuid4().hex[:1]
#     email = f"test{date_part}_{unique_id}@test.fh.co"
#
#     return {
#         "full_name": full_name,
#         "email": email
#     }



def _get_next_daily_counter():
    today_full = datetime.now().strftime("%Y%m%d")
    today_key = datetime.now().strftime("%m%d")

    if COUNTER_FILE.exists():
        data = json.loads(COUNTER_FILE.read_text())
    else:
        data = {}

    if data.get("date") != today_full:
        data = {"date": today_full, "value": 0}

    data["value"] += 1

    COUNTER_FILE.write_text(json.dumps(data))
    return data["value"], today_key


def generate_user():
    seq, today_key = _get_next_daily_counter()

    first_name = random.choice(MOVIE_FIRST_NAMES).capitalize()
    last_name = random.choice(MOVIE_LAST_NAMES).capitalize()
    full_name = f"{first_name} {last_name}"
    email = f"test{today_key}_{seq}@test.fh.co"

    return {
        "full_name": full_name,
        "email": email
    }

