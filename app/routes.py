from flask import Blueprint, request, jsonify
from .db import get_connection

bp = Blueprint("main", __name__)

@bp.get("/")
def home():
    return "<h1>SecureShop</h1><p><a href='/products'>Products</a></p>"

@bp.get("/health")
def health():
    return jsonify(status="ok")

@bp.get("/products")
def products():
    with get_connection() as conn:
        rows = conn.execute("SELECT id, name, price FROM products").fetchall()
    return jsonify([{"id": r[0], "name": r[1], "price": r[2]} for r in rows])

@bp.get("/search")
def search():
    term = request.args.get("q", "")
    query = "SELECT id, name, price FROM products WHERE name LIKE ?"
    with get_connection() as conn:
        rows = conn.execute(query, (f"%{term}%",)).fetchall()
    return jsonify([{"id": r[0], "name": r[1], "price": r[2]} for r in rows])
