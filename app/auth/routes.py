"""Authentication routes."""

from flask import Blueprint, redirect, render_template, url_for
from flask_login import logout_user


auth_bp = Blueprint("auth", __name__, url_prefix="/admin")


@auth_bp.get("/login")
def login():
    """Render the admin login page."""
    return render_template("auth/login.html")


@auth_bp.post("/logout")
def logout():
    """Log out the current admin user."""
    logout_user()
    return redirect(url_for("auth.login"))
