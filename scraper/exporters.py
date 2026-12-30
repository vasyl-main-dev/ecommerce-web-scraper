import csv
from dataclasses import asdict
from pathlib import Path

from scraper.models import Product

PRODUCT_FIELDS = [
    "title",
    "price",
    "currency",
    "availability",
    "rating",
    "product_url",
    "image_url",
]


def export_to_csv(products: list[Product], file_path: str | Path) -> Path:
    path = Path(file_path)

    if path.suffix.lower() != ".csv":
        raise ValueError("The file must be .csv")

    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=PRODUCT_FIELDS)
        product_rows = (asdict(product) for product in products)
        writer.writeheader()
        writer.writerows(product_rows)

    return path
