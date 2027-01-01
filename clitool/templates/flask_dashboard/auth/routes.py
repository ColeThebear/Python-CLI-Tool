# Authentication routes for the Flask Dashboard application

from flask import (
    Blueprint,
    abort,
    current_app,
    flash,
    redirect,
    render_template,
    session,
    url_for,
)
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

from . import db
from .forms import LoginForm, LogoutForm, RegisterForm

auth_bp = Blueprint("auth", __name__)

# Slows down password guessing. Counts are kept in memory, per process: with several
# workers, use shared storage such as Redis. Behind a proxy, set up Werkzeug's ProxyFix.
limiter = Limiter(get_remote_address, storage_uri="memory://")

@auth_bp.route("/login", methods=["GET", "POST"])
@limiter.limit("10 per minute", methods=["POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        path = current_app.config["DATABASE_PATH"]
        if db.verify_user(path, form.username.data, form.password.data):
            session.clear()
            session["token"] = db.create_session(path, form.username.data)
            return redirect(url_for("auth.dashboard"))
        flash("Incorrect username or password.", "error")
    return render_template("login.html", form=form)

@auth_bp.route("/register", methods=["GET", "POST"])
@limiter.limit("10 per minute", methods=["POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        path = current_app.config["DATABASE_PATH"]
        if db.create_user(path, form.username.data, form.password.data):
            flash("Account created!", "success")
            return redirect(url_for("auth.login"))
        flash("That username is already taken.", "error")
    return render_template("register.html", form=form)

@auth_bp.route("/dashboard")
def dashboard():
    user = db.get_session_user(current_app.config["DATABASE_PATH"], session.get("token", ""))
    if user is None:
        return redirect(url_for("auth.login"))
    return render_template("dashboard.html", user=user, logout_form=LogoutForm())

# POST only, so that other sites can't log users out with a link or an image
@auth_bp.route("/logout", methods=["POST"])
def logout():
    if not LogoutForm().validate_on_submit():
        abort(400)
    db.delete_session(current_app.config["DATABASE_PATH"], session.get("token", ""))
    session.clear()
    return redirect(url_for("auth.login"))
