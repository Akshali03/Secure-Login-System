import os
import re
import secrets
import sqlite3

from datetime import timedelta

from dotenv import load_dotenv

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session
)

from flask_bcrypt import Bcrypt

from database import (
    create_table,
    get_user_by_email,
    create_user
)


# ==========================================
# APP CONFIGURATION
# ==========================================

load_dotenv()

app = Flask(__name__)

app.config["SECRET_KEY"] = (
    os.getenv("SECRET_KEY")
    or secrets.token_hex(32)
)

app.config["SESSION_COOKIE_HTTPONLY"] = True

app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

app.config["SESSION_COOKIE_SECURE"] = False

app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(
    minutes=30
)


# ==========================================
# BCRYPT INITIALIZATION
# ==========================================

bcrypt = Bcrypt(app)


# ==========================================
# CREATE DATABASE TABLE
# ==========================================

create_table()


# ==========================================
# HOME ROUTE
# ==========================================

@app.route("/")
def home():

    return render_template("home.html")


# ==========================================
# REGISTER ROUTE
# ==========================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        full_name = request.form.get(
            "full_name", ""
        ).strip()

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get(
            "password", ""
        )

        confirm_password = request.form.get(
            "confirm_password", ""
        )

        # Check empty fields

        if not all([
            full_name,
            email,
            password,
            confirm_password
        ]):

            return render_template(
                "register.html",
                error="All fields are required."
            )

        # Validate full name

        if len(full_name) < 3:

            return render_template(
                "register.html",
                error="Name must contain at least 3 characters."
            )

        # Validate email

        if not re.fullmatch(
            r"[^\s@]+@[^\s@]+\.[^\s@]+",
            email
        ):

            return render_template(
                "register.html",
                error="Please enter a valid email address."
            )

        # Minimum password length

        if len(password) < 8:

            return render_template(
                "register.html",
                error="Password must contain at least 8 characters."
            )

        # Bcrypt maximum password size

        if len(password.encode("utf-8")) > 72:

            return render_template(
                "register.html",
                error="Password must not exceed 72 bytes."
            )

        # Uppercase letter

        if not re.search(r"[A-Z]", password):

            return render_template(
                "register.html",
                error="Password must contain an uppercase letter."
            )

        # Lowercase letter

        if not re.search(r"[a-z]", password):

            return render_template(
                "register.html",
                error="Password must contain a lowercase letter."
            )

        # Number

        if not re.search(r"[0-9]", password):

            return render_template(
                "register.html",
                error="Password must contain a number."
            )

        # Special character

        if not re.search(r"[^A-Za-z0-9]", password):

            return render_template(
                "register.html",
                error="Password must contain a special character."
            )

        # Confirm password

        if password != confirm_password:

            return render_template(
                "register.html",
                error="Passwords do not match."
            )

        # Check existing user

        existing_user = get_user_by_email(email)

        if existing_user:

            return render_template(
                "register.html",
                error="Email is already registered."
            )

        # Generate secure password hash

        password_hash = bcrypt.generate_password_hash(
            password
        ).decode("utf-8")

        # Save user into database

        try:

            create_user(
                full_name,
                email,
                password_hash
            )

        except sqlite3.IntegrityError:

            return render_template(
                "register.html",
                error="Email is already registered."
            )

        # Registration successful

        return render_template(
            "register.html",
            success=(
                "Account created successfully! "
                "You can now sign in."
            )
        )

    return render_template("register.html")


# ==========================================
# LOGIN ROUTE
# ==========================================

@app.route("/login", methods=["GET", "POST"])
def login():

    # If user is already logged in

    if "user_id" in session:

        return redirect(
            url_for("dashboard")
        )

    if request.method == "POST":

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get(
            "password", ""
        )

        # Check empty fields

        if not email or not password:

            return render_template(
                "login.html",
                error="Email and password are required."
            )

        # Check bcrypt password byte limit

        if len(password.encode("utf-8")) > 72:

            return render_template(
                "login.html",
                error="Invalid email or password."
            )

        # Find user in database

        user = get_user_by_email(email)

        # User does not exist

        if user is None:

            return render_template(
                "login.html",
                error="Invalid email or password."
            )

        # Verify password with bcrypt

        password_valid = bcrypt.check_password_hash(
            user["password_hash"],
            password
        )

        # Wrong password

        if not password_valid:

            return render_template(
                "login.html",
                error="Invalid email or password."
            )

        # Clear old session

        session.clear()

        # Create new authenticated session

        session["user_id"] = user["id"]

        session.permanent = True

        # Redirect to protected dashboard

        return redirect(
            url_for("dashboard")
        )

    return render_template("login.html")


# ==========================================
# PROTECTED DASHBOARD ROUTE
# ==========================================

@app.route("/dashboard")
def dashboard():

    # Block unauthenticated users

    if "user_id" not in session:

        return redirect(
            url_for("login")
        )

    # Get logged-in user from database

    from database import get_connection

    connection = get_connection()

    try:

        user = connection.execute(
            """
            SELECT id, full_name, email
            FROM users
            WHERE id = ?
            """,
            (session["user_id"],)
        ).fetchone()

    finally:

        connection.close()

    # If user no longer exists

    if user is None:

        session.clear()

        return redirect(
            url_for("login")
        )

    # Display authenticated user dashboard

    return render_template(
        "dashboard.html",
        user=user
    )


# ==========================================
# LOGOUT ROUTE
# ==========================================

@app.route("/logout")
def logout():

    # Remove authenticated session

    session.clear()

    # Redirect back to login

    return redirect(
        url_for("login")
    )


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )