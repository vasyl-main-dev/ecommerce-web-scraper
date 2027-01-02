import csv
import json
from dataclasses import asdict
from decimal import Decimal
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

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


def _json_serializer(value: object) -> str:
    if isinstance(value, Decimal):
        return str(value)
    raise TypeError(f"Not JSON serializable type: {type(value).__name__}")


def export_to_json(products: list[Product], file_path: str | Path) -> Path:
    path = Path(file_path)

    if path.suffix.lower() != ".json":
        raise ValueError("The file must be .json")

    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        product_rows = [asdict(product) for product in products]
        json.dump(product_rows, file, indent=4, ensure_ascii=False, default=_json_serializer)
    return path


def export_to_xlsx(products: list[Product], file_path: str | Path) -> Path:
    path = Path(file_path)

    if path.suffix.lower() != ".xlsx":
        raise ValueError("The file must be .xlsx")

    path.parent.mkdir(parents=True, exist_ok=True)

    workbook = Workbook()
    worksheet = workbook.active

    worksheet.title = "Products"
    worksheet.append(PRODUCT_FIELDS)

    for product in products:
        row = [getattr(product, field) for field in PRODUCT_FIELDS]
        worksheet.append(row)

    workbook.save(path)
    return path
