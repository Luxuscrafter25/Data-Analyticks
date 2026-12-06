from sqlalchemy import func, extract
from app.extensions import db
from app.models import Sale

class AnalyticsService:
    @staticmethod
    def overview():
        total_revenue, order_count, units, average = db.session.query(
            func.coalesce(func.sum(Sale.quantity * Sale.unit_price), 0),
            func.count(Sale.id), func.coalesce(func.sum(Sale.quantity), 0),
            func.coalesce(func.avg(Sale.quantity * Sale.unit_price), 0)
        ).one()
        return {"revenue": round(float(total_revenue), 2), "orders": int(order_count),
                "units": int(units), "average_order": round(float(average), 2)}

    @staticmethod
    def group_by(field):
        columns = {"product": Sale.product, "region": Sale.region,
                   "category": Sale.category, "channel": Sale.channel}
        column = columns[field]
        rows = db.session.query(column.label("label"),
            func.round(func.sum(Sale.quantity * Sale.unit_price), 2).label("revenue"),
            func.sum(Sale.quantity).label("units")
        ).group_by(column).order_by(func.sum(Sale.quantity * Sale.unit_price).desc()).all()
        return [{"label": r.label, "revenue": float(r.revenue or 0), "units": int(r.units or 0)} for r in rows]

    @staticmethod
    def monthly():
        rows = db.session.query(
            extract("year", Sale.order_date).label("year"),
            extract("month", Sale.order_date).label("month"),
            func.round(func.sum(Sale.quantity * Sale.unit_price), 2).label("revenue")
        ).group_by("year", "month").order_by("year", "month").all()
        return [{"month": f"{int(r.year):04d}-{int(r.month):02d}", "revenue": float(r.revenue or 0)} for r in rows]
