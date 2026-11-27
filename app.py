import os
from flask import Flask, jsonify, request
from config import Config
from db import init_db
from r_engine import predict_price_combined
from routes.helpers import current_user
from routes.auth import auth_bp
from routes.user import user_bp
from routes.farmer import farmer_bp
from routes.delivery import delivery_bp
from routes.admin import admin_bp
from routes.datascience import ds_bp


def create_app(db_path=None):
    if db_path:
        Config.DATABASE_PATH = db_path

    app = Flask(__name__, static_folder="static", template_folder="templates")
    app.config.from_object(Config)

    init_db(Config.DATABASE_PATH)

    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(farmer_bp)
    app.register_blueprint(delivery_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(ds_bp)

    @app.context_processor
    def inject_globals():
        user = current_user()
        from flask import session
        cart = session.get("cart", {})
        cart_count = int(sum(float(v) for v in cart.values()))
        return {"current_user": user, "cart_count": cart_count, "cart_map": cart}

    @app.route("/health")
    def health():
        return jsonify({"status": "healthy", "stack": "python-flask-sql-r"})

    @app.route("/api/predict-price", methods=["POST"])
    def api_predict_price():
        data = request.get_json(silent=True) or {}
        commodity = data.get("Commodity")
        state = data.get("State")
        min_p = data.get("minPrice", data.get("Min Price"))
        max_p = data.get("maxPrice", data.get("Max Price"))
        if not commodity or not state or min_p is None or max_p is None:
            return jsonify({"success": False, "error": "Missing Commodity, State, minPrice, or maxPrice"}), 400
        # API accepts quintal prices directly or per-kg if unit='kg'
        if data.get("unit") == "kg":
            res = predict_price_combined(commodity, state, float(min_p), float(max_p))
            return jsonify({"success": True, **res})
        res = predict_price_combined(commodity, state, float(min_p) / 100.0, float(max_p) / 100.0)
        return jsonify({"success": True, "predicted_price": res["python_price_quintal"], **res})

    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="127.0.0.1", port=port, debug=False)
