import re
from functools import wraps
from flask import Blueprint, abort, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash
from .db import get_db

security_bp = Blueprint("security", __name__)
USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9_]{3,30}$")


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            abort(401)
        return view(*args, **kwargs)
    return wrapped


def role_required(role):
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            if session.get("role") != role:
                abort(403)
            return view(*args, **kwargs)
        return wrapped
    return decorator


@security_bp.get("/")
def home():
    return render_template("home.html")


@security_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if not USERNAME_PATTERN.fullmatch(username):
            abort(400, description="Username must be 3–30 letters, numbers, or underscores.")
        # Parameterized query prevents user input from becoming SQL syntax.
        user = get_db().execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]
            return redirect(url_for("security.dashboard"))
        flash("Invalid username or password.")
    return render_template("login.html")


@security_bp.get("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", username=session.get("username"))


@security_bp.get("/admin")
@login_required
@role_required("admin")
def admin():
    return "Admin-only area"


@security_bp.get("/logout")
def logout():
    session.clear()
    return redirect(url_for("security.home"))
