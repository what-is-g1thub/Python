from pathlib import Path
from tempfile import TemporaryDirectory
from storage import load_records, save_records

sample = [
    {"id": 1, "title": "A", "category": "x", "amount": 2, "completed": False},
]
with TemporaryDirectory() as directory:
    path = Path(directory) / "data.json"
    save_records(path, sample)
    assert load_records(path) == sample

print("Все проверки хранения пройдены")
