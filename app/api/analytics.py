from flask import jsonify
from app.api import api_bp
from app.services.analytics_service import AnalyticsService

@api_bp.get("/analytics/overview")
def overview():
    return jsonify(data=AnalyticsService.overview())

@api_bp.get("/analytics/breakdown/<field>")
def breakdown(field):
    if field not in {"product", "region", "category", "channel"}:
        return jsonify(error="Unsupported breakdown. Use product, region, category or channel."), 400
    return jsonify(data=AnalyticsService.group_by(field))

@api_bp.get("/analytics/monthly")
def monthly():
    return jsonify(data=AnalyticsService.monthly())

@api_bp.get("/health")
def health():
    return jsonify(status="ok", service="data-analytics-api", version="1.0.0")
