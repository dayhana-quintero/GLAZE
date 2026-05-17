"""Payments routes."""

from flask import Blueprint, jsonify, render_template


payments_bp = Blueprint("payments", __name__)


@payments_bp.get("/checkout/success")
def checkout_success():
    """Render the successful checkout page."""
    return render_template("payments/success.html")


@payments_bp.get("/checkout/cancel")
def checkout_cancel():
    """Render the cancelled checkout page."""
    return render_template("payments/cancel.html")


@payments_bp.post("/webhooks/stripe")
def stripe_webhook():
    """Placeholder endpoint for Stripe webhook handling."""
    return jsonify({"status": "received"}), 200
