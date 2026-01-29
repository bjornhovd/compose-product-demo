import os
from functools import wraps

from flask import Flask, render_template, request, redirect, url_for, session
from sqlalchemy import create_engine, text

app = Flask(__name__)

DATABASE_URL = os.environ.get("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is required")

app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret")

ADMIN_USER = os.environ.get("ADMIN_USER", "admin")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "adminpw")

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS products (
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL,
  price_cents INTEGER NOT NULL DEFAULT 0,
  description TEXT NOT NULL DEFAULT '',
  image_url TEXT NOT NULL DEFAULT '',
  in_stock BOOLEAN NOT NULL DEFAULT TRUE
);
"""

def ensure_schema():
    with engine.begin() as conn:
        conn.execute(text(SCHEMA_SQL))

def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get("is_admin"):
            return redirect(url_for("admin_login", next=request.path))
        return fn(*args, **kwargs)
    return wrapper

@app.get("/")
def shop():
    ensure_schema()
    with engine.begin() as conn:
        products = conn.execute(
            text("""
              SELECT id, name, price_cents, description, image_url, in_stock
              FROM products
              WHERE in_stock = TRUE
              ORDER BY id DESC
            """)
        ).all()
    return render_template("shop.html", products=products)

@app.get("/admin/login")
def admin_login():
    return render_template("admin_login.html", next=request.args.get("next", "/admin"))

@app.post("/admin/login")
def admin_login_post():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    next_url = request.form.get("next", "/admin")

    if username == ADMIN_USER and password == ADMIN_PASSWORD:
        session["is_admin"] = True
        return redirect(next_url)

    return render_template("admin_login.html", next=next_url, error="Invalid credentials")

@app.post("/admin/logout")
def admin_logout():
    session.clear()
    return redirect(url_for("shop"))

@app.get("/admin")
@admin_required
def admin_page():
    ensure_schema()
    with engine.begin() as conn:
        products = conn.execute(
            text("SELECT id, name, price_cents, description, image_url, in_stock FROM products ORDER BY id DESC")
        ).all()
    return render_template("admin.html", products=products)

@app.post("/admin/add")
@admin_required
def admin_add():
    ensure_schema()
    name = request.form.get("name", "").strip()
    description = request.form.get("description", "").strip()
    image_url = request.form.get("image_url", "").strip()
    in_stock = request.form.get("in_stock") == "on"
    price_dollars = request.form.get("price", "0").strip()

    if not name:
        return redirect(url_for("admin_page"))

    try:
        price_cents = int(round(float(price_dollars) * 100))
    except ValueError:
        price_cents = 0

    with engine.begin() as conn:
        conn.execute(
            text("""
              INSERT INTO products (name, price_cents, description, image_url, in_stock)
              VALUES (:name, :price_cents, :description, :image_url, :in_stock)
            """),
            {
                "name": name,
                "price_cents": price_cents,
                "description": description,
                "image_url": image_url,
                "in_stock": in_stock,
            },
        )
    return redirect(url_for("admin_page"))

@app.post("/admin/update/<int:pid>")
@admin_required
def admin_update(pid: int):
    name = request.form.get("name", "").strip()
    description = request.form.get("description", "").strip()
    image_url = request.form.get("image_url", "").strip()
    in_stock = request.form.get("in_stock") == "on"
    price_dollars = request.form.get("price", "0").strip()

    if not name:
        return redirect(url_for("admin_page"))

    try:
        price_cents = int(round(float(price_dollars) * 100))
    except ValueError:
        price_cents = 0

    with engine.begin() as conn:
        conn.execute(
            text("""
              UPDATE products
              SET name=:name, price_cents=:price_cents, description=:description,
                  image_url=:image_url, in_stock=:in_stock
              WHERE id=:id
            """),
            {
                "id": pid,
                "name": name,
                "price_cents": price_cents,
                "description": description,
                "image_url": image_url,
                "in_stock": in_stock,
            },
        )
    return redirect(url_for("admin_page"))

@app.post("/admin/delete/<int:pid>")
@admin_required
def admin_delete(pid: int):
    with engine.begin() as conn:
        conn.execute(text("DELETE FROM products WHERE id=:id"), {"id": pid})
    return redirect(url_for("admin_page"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
