from datetime import date, timedelta
from decimal import Decimal
from app.extensions import db
from app.models import Sale
from app.repositories.sales_repository import SalesRepository

def seed_demo_data():
    if SalesRepository.count():
        return
    products = [
        ("Laptop Pro", "Computers", 1299), ("Monitor 27", "Displays", 329),
        ("Mechanical Keyboard", "Accessories", 109), ("Wireless Mouse", "Accessories", 49),
        ("Noise Cancelling Headphones", "Audio", 189), ("4K Webcam", "Video", 129)
    ]
    regions = ["North", "South", "East", "West"]
    for i in range(72):
        product, category, price = products[i % len(products)]
        db.session.add(Sale(
            order_number=f"DEMO-{i+1:04d}", order_date=date(2025, 1, 1) + timedelta(days=i*5),
            product=product, category=category, region=regions[i % 4],
            country="Germany", quantity=(i % 5)+1,
            unit_price=Decimal(str(price + (i % 7)*3)),
            customer_type="Returning" if i % 3 else "New",
            channel=["Online", "Retail", "Partner"][i % 3]
        ))
    db.session.commit()
