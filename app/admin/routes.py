"""Admin routes."""

from flask import Blueprint, render_template
from flask_login import login_required


admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.get("/")
@login_required
def dashboard():
    """Render the admin dashboard."""
    return render_template("admin/dashboard.html")
