import csv
from pathlib import Path
from dataclasses import asdict

from scraper.models import Product

fieldnames = [
    "title",
    "price",
    "currency",
    "availability",
    "rating",
    "product_url",
    "image_url",
]


def export_to_scv(products: list[Product], file_path: str | Path) -> Path:
    path = Path(file_path)

    if path.suffix.lower() != ".csv":
        path = path.with_suffix(".csv")

    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        product_rows = (asdict(product) for product in products)
        writer.writerows(product_rows)
        print(f"Successfully exported to CSV: {file_path}")

        return path
