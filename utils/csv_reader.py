import csv
from pathlib import Path

def read_csv(file_path="data/login_page.csv"):
    rows = []
    path = Path(file_path)
    with path.open(mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            rows.append((row["username"], row["password"], row["expected"]))
        return rows