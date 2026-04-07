from flask import Flask
from config import Config
from models import db
from routes.product import product_bp
from routes.alerts import alerts_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    app.register_blueprint(product_bp)
    app.register_blueprint(alerts_bp)

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)