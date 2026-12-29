
from pathlib import Path
from openpyxl import load_workbook


def read_excel(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError("Excel file not found.")

    if path.suffix.lower() not in (".xlsx", ".xlsm"):
        raise ValueError("Only XLSX and XLSM files are supported.")

    workbook = load_workbook(
        filename=path,
        read_only=True,
        data_only=True
    )

    result = {}

    try:
        for sheet in workbook.worksheets:
            rows = []

            for row in sheet.iter_rows(values_only=True):
                rows.append(list(row))

            result[sheet.title] = rows
    finally:
        workbook.close()

    return {
        "file_name": path.name,
        "sheets": result
    }
