import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "farmers-marketplace-secret-key-2026")
    # Standard SQL Configuration (MySQL 8.0 when MYSQL_HOST/MYSQL_PASSWORD are set, else local SQL DB)
    SQL_DIALECT = os.environ.get("SQL_DIALECT", "mysql" if os.environ.get("MYSQL_PASSWORD") else "sql")
    MYSQL_HOST = os.environ.get("MYSQL_HOST", "localhost")
    MYSQL_PORT = int(os.environ.get("MYSQL_PORT", "3306"))
    MYSQL_USER = os.environ.get("MYSQL_USER", "root")
    MYSQL_PASSWORD = os.environ.get("MYSQL_PASSWORD", "")
    MYSQL_DB = os.environ.get("MYSQL_DB", "farmers_marketplace")
    DATABASE_PATH = os.environ.get("DATABASE_PATH", os.path.join(BASE_DIR, "farmers_marketplace.db"))
    SCHEMA_SQL_PATH = os.path.join(BASE_DIR, "schema.sql")
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
    GRAPHS_FOLDER = os.path.join(BASE_DIR, "static", "graphs")
    DATA_CSV_PATH = os.path.join(BASE_DIR, "data", "Price_Agriculture_commodities_Week.csv")
    ML_DIR = os.path.join(BASE_DIR, "backend", "ml")
    R_DIR = os.path.join(BASE_DIR, "backend", "r_analytics")

    ADMIN_EMAIL = os.environ.get("ADMIN_EMAIL", "admin@example.com")
    ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin123")
    RAZORPAY_KEY_ID = os.environ.get("RAZORPAY_KEY_ID", "")
    RAZORPAY_KEY_SECRET = os.environ.get("RAZORPAY_KEY_SECRET", "")
    RAZORPAY_SANDBOX_SECRET = os.environ.get("RAZORPAY_SANDBOX_SECRET", "fims_rzp_sandbox_secret_2026")
    MAX_CONTENT_LENGTH = 8 * 1024 * 1024  # 8 MB uploads
