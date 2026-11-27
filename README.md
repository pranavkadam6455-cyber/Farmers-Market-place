# Farmers Market Place — Python, R & SQL Edition

A full-stack direct farm-to-consumer marketplace, inventory management, and agricultural data science platform powered exclusively by **Python (Flask, SQL, Scikit-Learn)** and **R (Statistical Modeling & Analytics)** with **zero JavaScript**.

---

## Technology Stack

- **Web Application & Templates**: Python 3.12+, Flask, Jinja2, Pure HTML5 + CSS3 (Zero JS)
- **Database**: Standard **SQL** ([schema.sql](schema.sql) for MySQL 8.0 when `MYSQL_PASSWORD` is configured, with automatic local SQL database `farmers_marketplace.db` fallback)
- **Payments**: Razorpay (UPI / Card / NetBanking / Wallet) with HMAC-SHA256 verification + Cash on Delivery (COD)
- **Machine Learning & Data Science (Python)**: `ds_pipeline/` (`HistGradientBoostingRegressor`, `RandomForestRegressor`, `Ridge`, K-Means + PCA, SciPy hypothesis testing)
- **Statistical Modeling & Analytics (R)**: `backend/r_analytics/` (`train_and_analyze.R`, `predict_price.R`, `inventory_analytics.R`, `ds_eda_and_stats.R`)

---

## Product Categories

`Fruit` · `Vegetable` · `Dairy Product` · `Pulses` · `Cereals` · `Grains` · `Spice & Herbs` — with `238+` products and a unique image per product.

---

## Project Structure

- `app.py` — Main Flask application and `/api/predict-price` + `/health` endpoints
- `schema.sql` — Standard MySQL 8.0 / ANSI SQL DDL schema
- `db.py` — SQL database adapter (MySQL 8.0 via `PyMySQL` or local SQL file), atomic transactions, and catalog seeding
- `generate_product_images.py` — Pillow-based unique PNG generator ensuring every product has its own distinct image
- `razorpay_service.py` — Razorpay payment link & HMAC-SHA256 signature verification
- `ds_pipeline/` — End-to-end Data Science pipeline (`run_pipeline.py`) and benchmarked artifacts
- `notebooks/agri_price_data_science.ipynb` — Exploratory & predictive modeling storytelling notebook
- `backend/r_analytics/` — R statistical modeling, diagnostics, and forecasting scripts
- `templates/` & `static/` — Pure HTML/CSS user interface and unique product images

---

## Getting Started

### 1. Install Python Dependencies
```bash
cd Final-Year-Project-main
pip install -r requirements.txt
```

### 2. Optional: Connect to MySQL 8.0 Server
Import `schema.sql` or let the app initialize the `farmers_marketplace` database automatically:
```powershell
$env:MYSQL_HOST = "localhost"
$env:MYSQL_USER = "root"
$env:MYSQL_PASSWORD = "your_mysql_password"
$env:MYSQL_DB = "farmers_marketplace"
```
*(If `MYSQL_PASSWORD` is not set, the app uses `farmers_marketplace.db` via standard SQL automatically.)*

### 3. Run the Application
```bash
python app.py
```
Open **`http://127.0.0.1:5000`**.

### 4. Run Tests
```bash
python -m unittest discover -s tests -v
```

---

## Default Demo Accounts

| Role | Email | Password |
| :--- | :--- | :--- |
| **Admin** | `admin@example.com` | `admin123` |
| **Farmer** | `farmer@example.com` | `farmer123` |
| **Consumer** | `buyer@example.com` | `buyer123` |
| **Delivery Partner** | `delivery@example.com` | `delivery123` |
