from flask import Blueprint
from models import Product, Inventory, Warehouse

alerts_bp = Blueprint('alerts', __name__)

@alerts_bp.route('/api/companies/<int:company_id>/alerts/low-stock')
def low_stock(company_id):

    alerts = []

    inventories = Inventory.query.all()

    for inv in inventories:
        if inv.quantity < 10:  # simple threshold
            product = Product.query.get(inv.product_id)
            warehouse = Warehouse.query.get(inv.warehouse_id)

            if warehouse.company_id != company_id:
                continue

            alerts.append({
                "product_id": product.id,
                "product_name": product.name,
                "sku": product.sku,
                "warehouse_id": warehouse.id,
                "warehouse_name": warehouse.name,
                "current_stock": inv.quantity,
                "threshold": 10
            })

    return {
        "alerts": alerts,
        "total_alerts": len(alerts)
    }