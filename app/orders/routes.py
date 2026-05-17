"""Orders routes."""

from flask import Blueprint, render_template
from flask_login import login_required


orders_bp = Blueprint("orders", __name__, url_prefix="/admin/orders")


@orders_bp.get("/")
@login_required
def list_orders():
    """Render the admin orders page."""
    return render_template("orders/list.html")
