from pathlib import Path
from .dekorator import timer, required_column
import csv
import json

@required_column({"name", "age", "city"})
@timer
def read_csv(path):
    with Path(path).open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    clean = []
    for r in rows:
        name = (r.get("name") or "").strip()
        city = (r.get("city") or "").strip()
        age_raw = (r.get("age") or "").strip()

        if age_raw == "":
            continue
        try:
            age = int(age_raw)
        except ValueError:
            continue

        clean.append({"name": name, "age": age, "city": city})

    return clean

@timer
def write_json(path, obj):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)

@timer
def write_text(path, text):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    # text str olmalı
    p.write_text(str(text), encoding="utf-8")

