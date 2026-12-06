from sqlalchemy import select, func, desc
from app.extensions import db
from app.models import Sale

class SalesRepository:
    @staticmethod
    def get_by_id(sale_id):
        return db.session.get(Sale, sale_id)

    @staticmethod
    def get_by_order_number(order_number):
        return db.session.scalar(select(Sale).where(Sale.order_number == order_number))

    @staticmethod
    def list_sales(filters=None, page=1, per_page=25):
        stmt = select(Sale)
        filters = filters or {}
        if filters.get("search"):
            term = f"%{filters['search']}%"
            stmt = stmt.where((Sale.product.ilike(term)) | (Sale.order_number.ilike(term)))
        if filters.get("region"):
            stmt = stmt.where(Sale.region == filters["region"])
        if filters.get("product"):
            stmt = stmt.where(Sale.product == filters["product"])
        if filters.get("start_date"):
            stmt = stmt.where(Sale.order_date >= filters["start_date"])
        if filters.get("end_date"):
            stmt = stmt.where(Sale.order_date <= filters["end_date"])
        stmt = stmt.order_by(desc(Sale.order_date), desc(Sale.id))
        return db.paginate(stmt, page=page, per_page=per_page, error_out=False)

    @staticmethod
    def save(sale):
        db.session.add(sale)
        db.session.commit()
        return sale

    @staticmethod
    def delete(sale):
        db.session.delete(sale)
        db.session.commit()

    @staticmethod
    def count():
        return db.session.scalar(select(func.count()).select_from(Sale)) or 0
