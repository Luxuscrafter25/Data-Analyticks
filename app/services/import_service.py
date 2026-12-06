import csv
from io import TextIOWrapper
from app.services.sales_service import SalesService, ValidationError
from app.repositories.sales_repository import SalesRepository

class ImportService:
    @staticmethod
    def import_csv(file_storage):
        reader = csv.DictReader(TextIOWrapper(file_storage.stream, encoding="utf-8-sig"))
        created, errors = 0, []
        for line, row in enumerate(reader, start=2):
            try:
                SalesService.create(row)
                created += 1
            except (ValidationError, Exception) as exc:
                errors.append({"line": line, "error": str(exc)})
        return {"created": created, "errors": errors}
