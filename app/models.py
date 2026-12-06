from datetime import datetime, timezone
from app.extensions import db

class Sale(db.Model):
    __tablename__ = "sales"
    id = db.Column(db.Integer, primary_key=True)
    order_number = db.Column(db.String(32), unique=True, nullable=False, index=True)
    order_date = db.Column(db.Date, nullable=False, index=True)
    product = db.Column(db.String(120), nullable=False, index=True)
    category = db.Column(db.String(80), nullable=False, default="Other")
    region = db.Column(db.String(80), nullable=False)
    country = db.Column(db.String(80), nullable=False, default="Germany")
    quantity = db.Column(db.Integer, nullable=False)
    unit_price = db.Column(db.Numeric(12, 2), nullable=False)
    customer_type = db.Column(db.String(30), nullable=False, default="New")
    channel = db.Column(db.String(40), nullable=False, default="Online")
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    @property
    def revenue(self):
        return float(self.quantity * self.unit_price)

    def to_dict(self):
        return {
            "id": self.id, "order_number": self.order_number,
            "order_date": self.order_date.isoformat(), "product": self.product,
            "category": self.category, "region": self.region, "country": self.country,
            "quantity": self.quantity, "unit_price": float(self.unit_price),
            "revenue": round(self.revenue, 2), "customer_type": self.customer_type,
            "channel": self.channel, "created_at": self.created_at.isoformat()
        }
