import os
#import secrets
import time

from flask import (
    Flask,
    abort,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    session,
)
from werkzeug.security import check_password_hash, generate_password_hash

import db

app = Flask(__name__)
app.config.update(
    # Fix for flaw 2 (Cryptographic failure)
  # SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
    SECRET_KEY=bytes(str(time.time()), "ASCII"),
    SESSION_COOKIE_HTTP_ONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",

)
db.init_app(app)


def read_credentials():
    """Return (username, password) from the submitted form, or None if invalid."""
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    if not username.strip() or not password:
        return None
    return username.strip(), password


@app.get("/")
def index():
    return render_template("index.html", messages=db.get_messages())


@app.get("/session")
def session_status():
    return jsonify(logged_in=session.get("user_id") is not None)


@app.get("/messages")
def list_messages():
    return jsonify(messages=[dict(row) for row in db.get_messages()])


@app.get("/profiles/<int:user_id>")
def profile(user_id):
    if session.get("user_id") is None:
        return redirect("/login")
    # Fix for flaw 1 (Broken access control).
  # if user_id != session.get("user_id"):
  #     return abort(403)
    user = db.get_user_by_id(user_id)
    if user is None:
        abort(404)
    return render_template(
        "profile.html",
        username=user["username"],
        message_count=db.count_messages(user["id"]),
    )


@app.get("/login")
def login_page():
    return render_template("login.html")


@app.get("/signup")
def signup_page():
    return render_template("signup.html")


@app.post("/signup")
def signup():
    credentials = read_credentials()
    if credentials is None:
        flash("username and password are required")
        return render_template("signup.html"), 400
    username, password = credentials

    if not db.create_user(username, generate_password_hash(password)):
        flash("username is already taken")
        return render_template("signup.html"), 409

    flash("account created")
    return redirect("/login")


@app.post("/login")
def login():
    credentials = read_credentials()
    if credentials is None:
        flash("username and password are required")
        return render_template("login.html"), 400
    username, password = credentials

    user = db.get_user_by_username(username)
    if user is None or not check_password_hash(user["password"], password):
        flash("invalid username or password")
        return render_template("login.html"), 401

    session.clear()
    session["user_id"] = user["id"]
    return redirect("/")


@app.post("/logout")
def logout():
    session.clear()
    return redirect("/")


@app.post("/message")
def post_message():
    user_id = session.get("user_id")
    if user_id is None:
        flash("you must be logged in to post")
        return redirect("/login")

    text = request.form.get("text", "")
    if not text:
        flash("text is required")
        return redirect("/")

    db.create_message(text, user_id)

    return redirect("/")


if __name__ == "__main__":
    app.run()
