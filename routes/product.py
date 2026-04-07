from flask import Blueprint, request, jsonify
from models import db, Product, Inventory
from decimal import Decimal

product_bp = Blueprint('product', __name__)

@product_bp.route('/api/products', methods=['POST'])
def create_product():
    data = request.json

    if not data.get("sku"):
        return {"error": "SKU required"}, 400

    existing = Product.query.filter_by(sku=data['sku']).first()
    if existing:
        return {"error": "SKU must be unique"}, 400

    try:
        product = Product(
            name=data['name'],
            sku=data['sku'],
            price=Decimal(str(data['price']))
        )

        db.session.add(product)
        db.session.flush()

        inventory = Inventory(
            product_id=product.id,
            warehouse_id=data['warehouse_id'],
            quantity=data.get('initial_quantity', 0)
        )

        db.session.add(inventory)
        db.session.commit()

        return {"message": "created", "product_id": product.id}

    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500