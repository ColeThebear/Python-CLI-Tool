# Authentication routes for the Flask Dashboard application

from flask import (
    Blueprint,
    current_app,
    flash,
    redirect,
    render_template,
    session,
    url_for,
)

from . import db
from .forms import LoginForm, RegisterForm

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        path = current_app.config["DATABASE_PATH"]
        if db.verify_user(path, form.username.data, form.password.data):
            session.clear()
            session["user"] = form.username.data
            return redirect(url_for("auth.dashboard"))
        flash("Incorrect username or password.", "error")
    return render_template("login.html", form=form)

@auth_bp.route("/register", methods=["GET", "POST"])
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
    if "user" not in session:
        return redirect(url_for("auth.login"))
    return render_template("dashboard.html", user=session["user"])

@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
