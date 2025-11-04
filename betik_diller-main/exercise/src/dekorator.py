from functools import wraps
import time
from pathlib import Path
import csv

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        t0 = time.perf_counter()
        result = func(*args, **kwargs)
        total_time = time.perf_counter() - t0
        print("total_time: ", total_time)
        return result
    return wrapper

def required_column(requireds: set[str]):
    def deco(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if not args:
                return func(*args, **kwargs)

            first = args[0]

            if isinstance(first, (str, Path)):
                p = Path(first)
                if not p.exists():
                    raise FileNotFoundError(f"Dosya bulunamadı: {p}")
                with p.open("r", encoding="utf-8", newline="") as f:
                    reader = csv.DictReader(f)
                    header = set(reader.fieldnames or [])
                    missing = set(requireds) - header
                    if missing:
                        raise ValueError("Eksik kolonlar: " + ", ".join(sorted(missing)))
                return func(*args, **kwargs)

            if isinstance(first, list):
                rows = first
                if not rows:
                    raise ValueError("Boş veri seti")
                first_row = rows[0]
                if not isinstance(first_row, dict):
                    raise TypeError("rows, sözlüklerden oluşan bir liste olmalı")
                keys = set(first_row.keys())
                missing = set(requireds) - keys
                if missing:
                    raise ValueError("Eksik kolonlar: " + ", ".join(sorted(missing)))
                return func(*args, **kwargs)
            return func(*args, **kwargs)
        return wrapper
    return deco

                

        
                


