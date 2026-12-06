from datetime import date
from decimal import Decimal, InvalidOperation
from app.models import Sale
from app.repositories.sales_repository import SalesRepository

class ValidationError(ValueError):
    pass

class SalesService:
    REQUIRED = ("order_date", "product", "region", "quantity", "unit_price")

    @classmethod
    def create(cls, payload):
        missing = [key for key in cls.REQUIRED if payload.get(key) in (None, "")]
        if missing:
            raise ValidationError("Missing required fields: " + ", ".join(missing))
        try:
            order_date = date.fromisoformat(str(payload["order_date"]))
            quantity = int(payload["quantity"])
            unit_price = Decimal(str(payload["unit_price"]))
        except (ValueError, TypeError, InvalidOperation):
            raise ValidationError("Date, quantity or unit price has an invalid format.")
        product = str(payload["product"]).strip()
        region = str(payload["region"]).strip()
        if not product or not region or quantity < 1 or unit_price < 0:
            raise ValidationError("Product and region are required; quantity must be positive and price cannot be negative.")
        import uuid
        sale = Sale(
            order_number=str(payload.get("order_number") or f"DA-{uuid.uuid4().hex[:10].upper()}"),
            order_date=order_date, product=product,
            category=str(payload.get("category") or "Other").strip(),
            region=region, country=str(payload.get("country") or "Germany").strip(),
            quantity=quantity, unit_price=unit_price,
            customer_type=str(payload.get("customer_type") or "New"),
            channel=str(payload.get("channel") or "Online")
        )
        return SalesRepository.save(sale)

    @staticmethod
    def delete(sale_id):
        sale = SalesRepository.get_by_id(sale_id)
        if not sale:
            return False
        SalesRepository.delete(sale)
        return True
