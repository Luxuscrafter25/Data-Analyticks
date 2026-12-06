from flask import jsonify, request
from app.api import api_bp
from app.repositories.sales_repository import SalesRepository
from app.services.sales_service import SalesService, ValidationError

@api_bp.get("/sales")
def get_sales():
    page = max(request.args.get("page", 1, type=int), 1)
    per_page = min(max(request.args.get("per_page", 25, type=int), 1), 100)
    filters = {k: request.args.get(k) for k in ("search", "region", "product", "start_date", "end_date")}
    pagination = SalesRepository.list_sales(filters, page, per_page)
    return jsonify(data=[s.to_dict() for s in pagination.items],
        pagination={"page": pagination.page, "per_page": pagination.per_page,
                    "total": pagination.total, "pages": pagination.pages})

@api_bp.post("/sales")
def create_sale():
    try:
        sale = SalesService.create(request.get_json(silent=True) or {})
        return jsonify(data=sale.to_dict()), 201
    except ValidationError as exc:
        return jsonify(error=str(exc)), 400

@api_bp.delete("/sales/<int:sale_id>")
def remove_sale(sale_id):
    if not SalesService.delete(sale_id):
        return jsonify(error="Sale not found"), 404
    return jsonify(deleted=True)
