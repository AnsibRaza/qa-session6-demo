# Plumbing shared by the tests: reading the search words from the data folder.
# The browser and the page come from fixtures (see conftest.py).
# Nothing here knows about a page. Page knowledge lives in the pages folder.

import csv
from pathlib import Path


def read_search_words(csv_file_name):
    csv_path = Path(__file__).parent / "data" / csv_file_name
    search_words = []
    with open(csv_path, newline="", encoding="utf-8-sig") as csv_file:
        for row in csv.DictReader(csv_file):
            search_words.append(row["search_word"])
    return search_words


def read_rental_machines(csv_file_name):
    csv_path = Path(__file__).parent / "data" / csv_file_name
    rental_machines = []
    with open(csv_path, newline="", encoding="utf-8-sig") as csv_file:
        for row in csv.DictReader(csv_file):
            rental_machines.append(row["machine_name"])
    return rental_machines
