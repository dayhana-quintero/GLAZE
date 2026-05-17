"""Catalog routes."""

from flask import Blueprint, render_template


catalog_bp = Blueprint("catalog", __name__)


@catalog_bp.get("/")
def home():
    """Render the storefront homepage."""
    return render_template("catalog/home.html")


@catalog_bp.get("/products")
def products():
    """Render the products listing page."""
    return render_template("catalog/products.html")
